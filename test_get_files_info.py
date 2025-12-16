from functions.get_files_info import get_files_info


def test():
    print("Result for current directory:")
    print(get_files_info("calculator", "."))

    print("Result for 'pkg' directory:")
    print(get_files_info("calculator", "pkg"))

    print("Result '/bin' current directory:")
    print(get_files_info("calculator", "/bin"))

    print("Result '../' current directory:")
    print(get_files_info("calculator", "../"))


if __name__ == "__main__":
    test()
