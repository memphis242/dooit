# Local installation

After committing and pushing changes to `main`, update this machine's local
dooit installation from the updated checkout:

```sh
/usr/bin/python3.12 -m pip install --user --no-deps .
```

Run the command from the repository root. Report any installation failure and
its cause, and verify that `dooit` resolves to the updated installation.
