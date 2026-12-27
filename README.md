# automate-knx-plugin
[![Unit Tests](https://github.com/majamassarini/automate-knx-plugin/actions/workflows/build.yml/badge.svg?branch=main)](https://github.com/majamassarini/automate-knx-plugin/actions/workflows/build.yml)
[![codecov](https://codecov.io/gh/majamassarini/automate-knx-plugin/branch/main/graph/badge.svg)](https://codecov.io/gh/majamassarini/automate-knx-plugin)
[![Documentation Status](https://readthedocs.org/projects/automate-knx-plugin/badge/?version=latest)](https://automate-knx-plugin.readthedocs.io/en/latest/?badge=latest)

The **KNX** plugin for [automate-home](https://github.com/majamassarini/automate-home):
it reads and writes KNX group addresses, through a USB interface or
KNXnet/IP, with [knx-stack](https://github.com/majamassarini/knx-stack).

## Installation

```shell
pip install automate-knx-plugin
```

automate-home's brain loads it when its `configuration.ini` has a
`[knx_usbhid]` or `[knxnet_ip]` section.

## Example

A [presence light](https://automate-home.readthedocs.io/en/latest/appliances.html#lightpresence) on a KNX actuator:
one performer switches it, another turns the presses of its wall switch
into forced events.

```yaml
- kind: appliance
  name: "study light"
  type: light.presence
  collection: Lights
  events: []

- kind: performer
  name: "study light command"
  for appliance: "study light"
  commands:
    - !knx_plugin.command.dpt_switch.OnOff { addresses: [0x0D17] }
  triggers: []

- kind: performer
  name: "study light switch"
  for appliance: "study light"
  commands: []
  triggers:
    - !knx_plugin.trigger.dpt_switch.On
      addresses: [0x0D17]
      events:
        - !home.appliance.light.event.forced.Event.On
    - !knx_plugin.trigger.dpt_switch.Off
      addresses: [0x0D17]
      events:
        - !home.appliance.light.event.forced.Event.Off
```

## Documentation

- [Performers](https://automate-home.readthedocs.io/en/latest/concepts/wiring.html#performers): how protocol
  triggers and commands connect devices to appliances
- [Appliance reference](https://automate-home.readthedocs.io/en/latest/appliances.html): every appliance type, its
  events and its states
- [automate-knx-plugin](https://automate-knx-plugin.readthedocs.io/en/latest/):
  every KNX trigger and command

## Contributing

Pull requests are welcome! Read [CONTRIBUTING.md](CONTRIBUTING.md) first: contributors accept the [Contributor License Agreement](https://github.com/majamassarini/automate-home/blob/main/CLA.md) once, by ticking a box in their first pull request.

## License

automate-knx-plugin is free software, licensed under the GNU Affero General Public License v3 (`AGPL-3.0-only`, see [LICENSE](LICENSE)). If you run a modified version for other people, for example as a service, you must offer them its source code. Versions published before this change keep their earlier license (MIT).

It is also available under a **commercial license**, for those who can't meet the AGPL's terms: contact the maintainer, Maja Massarini, through a GitHub issue.

The project follows the [REUSE](https://reuse.software) specification: every Python file starts with an SPDX header with the year it was created, and `REUSE.toml` covers the files that can't carry one.
