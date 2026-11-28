import ipaddress

def is_valid_ip(ip_address):
    try:
        ipaddress.IPv4Address(ip_address)
        return True
    except ValueError:
        return False

def main():
    start_ip = input("Enter the starting IP address: ")
    end_ip = input("Enter the ending IP address: ")

    if not (is_valid_ip(start_ip) and is_valid_ip(end_ip)):
        print("Invalid IP address")
        return

    start = int(ipaddress.IPv4Address(start_ip))
    end = int(ipaddress.IPv4Address(end_ip))

    for n in range(start, end + 1):
        print(ipaddress.IPv4Address(n))

if __name__ == "__main__":
    main()