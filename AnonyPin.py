"""Programmed by Anonpyos - 2026
**Instagram: @anes.__.hammouche
"""
import sys
import os
args = sys.argv
args_list = ["help", "output", "length"]
help_msg = f"Programmed by Anonypos - 2026\nOptions:\n{" "*2}--help{" " * (20 - len("--help"))}Show the help message.\n{" "*2}--output{" "* (20 - len("--output"))}Set the output path.\n{" "*2}--length{" "* (20 - len("--length"))}Set the pin length (default : 4)."
parameters = {}

def replace_char(string : str, char: str, index : int) -> str:
    if index == 0:
        return char+string[1:]
    else:
        return string[:index]+char+string[index+1:]
def create_pin(out_path: str, length : int):
    out = ""
    for i in range(10**length):
        out += f"{i:0{length}d}\n"
    final_path = os.path.join(os.getcwd(), out_path)
    with open(final_path, "w") as f:
        f.write(out)
    print(f"The wordlist was saved successfully in {final_path}\n")


if args[1:]:
    for arg in args[1:]:
        if arg.startswith("--"):
            if arg[len("--"):] in args_list:
                if arg[len("--"):] == "help":
                    print(help_msg)
                    sys.exit(0)
                elif arg[len("--"):] == "output":
                    try:
                        path = args[args.index(arg)+1]
                        if path.startswith("--"):
                            print("Error: Please specify the output path.")
                            sys.exit(1)
                        else:
                           parameters.update({"path" :  path})
                    except IndexError:
                        print("Error: Please specify the output path.")
                        sys.exit(1)
                elif arg[len("--"):] == "length":
                    try:
                        parameters.update({"length" :  int(args[args.index(arg)+1])})
                    except ValueError:
                        print("Error: Please specify the pin length.")
                        sys.exit(1)

            else:
                print(f"Invalid option.\n {" "*2}{args[0]} --help")
    if "--output" in args:
            if "--length" in args:
                create_pin(parameters["path"], parameters["length"])
            else:
                create_pin(parameters["path"], 4)
    else:
        print("Error: Unspecified output path.")
        sys.exit(1)
else:
    print("Error: Invalid options!\n"+help_msg)

