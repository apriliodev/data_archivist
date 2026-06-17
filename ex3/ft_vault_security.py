#!/usr/bin/env python3

def secure_archive(file_name: str, action: int = 0,
                   to_write: str = "") -> tuple[bool, str]:
    # 0 = read 1 = write
    if action == 0:
        try:
            with open(file_name, "r") as f:
                readed = f.read()
                return True, str(readed)
        except OSError as e:
            return (False, str(e))
    if action == 1:
        try:
            with open(file_name, "w") as f:
                f.write(to_write)
                return True, str("Content successfully written to file")
        except OSError as e:
            return (False, str(e))
    return False, str("Error")


def ft_vault_security() -> None:
    print("=== Cyber Archives Security ===")
    print("\nUsing 'secure_archive' to read from a nonexistent file:")
    res = secure_archive("/not/existing/file", 0)
    print(res)
    print("\nUsing ’secure_archive’ to read from an inaccessible file:")
    res = secure_archive("/etc/master.passwd", 0)
    print(res)
    print("\nUsing ’secure_archive’ to read from a regular file:")
    res = secure_archive("test.txt", 0)
    print(f"{res}")
    print("\nUsing ’secure_archive’ to write previous content to a new file:")
    res = secure_archive("test.txt", 1, "new.txt")
    print(res)


if __name__ == "__main__":
    ft_vault_security()
