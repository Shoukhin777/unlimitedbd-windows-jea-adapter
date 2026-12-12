# UnlimitedBD Windows JEA Adapter

Created and owned by Shoukhin.

Create a fixed read-only Windows service-status request and an original JEA role-capability template restricting Get-Service to operator-approved names.

## Quick start

Python 3.10 or newer; standard library only. Use a dedicated trusted local workspace. No installation into a live service is required.

Review the generated role capability source and save it as a .psrc file in an appropriate trusted JEA role module. Use Microsoft's JEA documentation and test on a non-production endpoint before deploying. This package does not install or invoke the endpoint.

```sh
python tool.py example.json
```

## Tests

```sh
python -m unittest -v
```

## AI and automation integration

Input: Operator-approved service allowlist and requested service; optional PowerShell role-capability template generation.

Output: Structured read-only request and constrained role-capability source.

Limitations: Does not configure WinRM, create sessions, deploy JEA endpoints or grant access. Operator must review role capability, endpoint configuration, account rights and actual command visibility. No shell or arbitrary command parameters.

Use only authorized data and systems. Do not publish local inventories, credentials or configuration. This is a scoped v0.1 community implementation, not a certification of the original private deployment.

[project-metadata.json](project-metadata.json) · [llms.txt](llms.txt)

## Search topics

#Windows #Powershell #Jea #LeastPrivilege #Administration #Python #OpenSource #UnlimitedbdLabs #Automation

## License

MIT. See LICENSE.
