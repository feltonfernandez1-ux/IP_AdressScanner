# IP Range Generator

A simple Python command-line tool that takes a starting and an ending IPv4 address and prints every IP address in between (inclusive).

## Features

- Validates both IPv4 addresses before doing anything
- Lists every address in the range, one per line
- Uses only Python's standard library, so there is nothing to install

## Requirements

- Python 3.3 or higher (uses the built-in `ipaddress` module)

## Usage

1. Clone or download this repository.
2. Run the script:

   ```bash
   python ip_range.py
   ```

3. Enter the starting and ending IP addresses when prompted.

> **Note:** Replace `ip_range.py` with whatever you named the script file.

### Example

```
$ python ip_range.py
Enter the starting IP address: 192.168.1.250
Enter the ending IP address: 192.168.2.3
192.168.1.250
192.168.1.251
192.168.1.252
192.168.1.253
192.168.1.254
192.168.1.255
192.168.2.0
192.168.2.1
192.168.2.2
192.168.2.3
```

If either address is not a valid IPv4 address, the program prints `Invalid IP address` and exits:

```
$ python ip_range.py
Enter the starting IP address: 192.168.1.300
Enter the ending IP address: 192.168.1.10
Invalid IP address
```

## How It Works

1. `is_valid_ip()` tries to parse the input with `ipaddress.IPv4Address()` and returns `True` or `False`.
2. Each valid address is converted to its integer form (for example, `192.168.1.1` becomes `3232235777`).
3. The program loops from the start integer to the end integer, converting each number back into a dotted IP address and printing it.

Working with integers makes it easy to cross octet boundaries correctly, such as going from `192.168.1.255` to `192.168.2.0`.

## Limitations

- **IPv4 only.** IPv6 addresses are rejected.
- **Order is not checked.** If the starting address is greater than the ending address, nothing is printed.
- **Large ranges produce large output.** A range like `0.0.0.0` to `255.255.255.255` would print over 4 billion lines.

## Ideas for Future Improvements

- Warn the user when the start IP is greater than the end IP
- Accept IPs as command-line arguments (using `argparse`)
- Support CIDR notation (for example, `192.168.1.0/24`)
- Add an option to save the output to a file
- Add IPv6 support

## License

Add your preferred license here (for example, MIT).
