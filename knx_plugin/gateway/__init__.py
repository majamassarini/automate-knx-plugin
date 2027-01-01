# SPDX-FileCopyrightText: 2021 Maja Massarini
# SPDX-License-Identifier: AGPL-3.0-only

from __future__ import annotations

import asyncio
import logging

from collections.abc import Callable, Iterable
from typing import Any, Optional, Union

import home
import knx_stack

from knx_plugin.message import Description
from knx_plugin.trigger import Trigger


class Gateway(home.protocol.Gateway):

    PROTOCOL = Description.PROTOCOL

    def __init__(
        self,
        client: Any,
        host: str = "0.0.0.0",
        port: int = 5555,
    ):
        self._client = client
        self._host = host
        self._port = port
        self._triggers: set[Trigger] = set()
        self._protocol_instance = None
        self._transport: Union[asyncio.Transport, None] = None

        address_table = knx_stack.AddressTable(
            knx_stack.Address(0x0000), [], 1000
        )
        self._association_table = knx_stack.AssociationTable(address_table, [])
        self._datapointtypes = knx_stack.GroupObjectTable()
        self._knx_state = None
        self._init_state()

        self.logger = logging.getLogger(__name__)

    def _init_state(self):
        raise NotImplementedError

    @property
    def protocol_instance(self):
        return self._protocol_instance

    async def disconnect(self) -> None:
        if self._transport:
            self._transport.close()

    def _associate(self, descriptions):
        for description in descriptions:
            description.associate(
                self._association_table, self._datapointtypes
            )

        self.logger.info(self._association_table)
        self.logger.info(self._datapointtypes)

    def _wrap_tasks(self, tasks: Iterable[Callable]):
        return [
            lambda msg, task=task: task(
                self._with_group_addresses(self.make_trigger(msg))
            )
            for task in tasks
        ]

    def _with_group_addresses(self, description: Optional[Trigger]):
        """
        A description received from the bus knows only its ASAP: fill in
        the group addresses associated with it, so it can be compared with
        the addresses of the commands (e.g. to recognize an echo).
        """
        if description is not None:
            tsaps = [
                tsap
                for asap in description.asaps
                for tsap in self._association_table.get_tsaps(asap)
            ]
            description.addresses = self._association_table.get_addresses(
                tsaps
            )
        return description

    def associate_commands(self, descriptions: Iterable[Description]) -> None:
        self._associate(descriptions)

    def associate_triggers(self, descriptions: Iterable[Trigger]) -> None:
        self._associate(descriptions)

    async def run(self, other_tasks: Iterable[Callable]) -> None:
        loop = asyncio.get_running_loop()
        while True:
            on_con_lost = loop.create_future()
            self._protocol_instance = self._client(
                on_con_lost, self._knx_state, self._wrap_tasks(other_tasks)
            )
            try:
                self._transport, _ = await loop.create_connection(
                    lambda: self._protocol_instance, self._host, self._port
                )
                try:
                    await on_con_lost
                finally:
                    if self._transport:
                        self._transport.close()
            except (TimeoutError, OSError) as e:
                self.logger.fatal(e)
                await asyncio.sleep(60)

    @staticmethod
    def make_trigger(
        msg: Union[
            knx_stack.layer.application.a_group_value_write.ind.Msg,
            knx_stack.layer.application.a_group_value_read.ind.Msg,
        ],
    ):
        logger = logging.getLogger(__name__)
        if (
            isinstance(
                msg, knx_stack.layer.application.a_group_value_write.ind.Msg
            )
            or isinstance(
                msg, knx_stack.layer.application.a_group_value_write.ind.Msg
            )
            or isinstance(
                msg, knx_stack.layer.application.a_group_value_read.req.Msg
            )
            or isinstance(
                msg, knx_stack.layer.application.a_group_value_write.req.Msg
            )
            or isinstance(
                msg, knx_stack.layer.application.a_group_value_write.con.Msg
            )
            or isinstance(
                msg, knx_stack.layer.application.a_group_value_write.con.Msg
            )
        ):
            trigger = Trigger.make_from(msg)
            logger.debug("{} for asaps {}".format(trigger.dpt, trigger.asaps))
            return trigger
        elif isinstance(
            msg, knx_stack.decode.knxnet_ip.core.connect.res.Msg
        ) or isinstance(msg, knx_stack.decode.knxnet_ip.tunneling.req.Msg):
            logger.debug("knxnet ip protocol knx message {}".format(msg))
            pass
        else:
            logger.error("Not a managed knx message {}".format(msg))

    async def writer(
        self,
        msgs: Iterable[
            Union[
                knx_stack.layer.application.a_group_value_write.req.Msg,
                knx_stack.layer.application.a_group_value_read.req.Msg,
            ]
        ],
        *args,
    ):
        while not self._protocol_instance:
            await asyncio.sleep(0.01)
        await self._protocol_instance.write(msgs, *args)


from knx_plugin.gateway import usbhid, knxnet_ip
