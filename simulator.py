instructions = {
    "add": False,
    "print": False,
    "scan_disk": True,
    "halt": True
}

guest = "[Guest]"

vmm = "[VMM]"

file_name = "guest_program.txt"

acc = 0

def main():
    with open(file_name,"r") as file:
        for line in file:
            line = line.strip()
            if not line:
                continue
            words = line.split()
            param = None
            if(len(words)>1):
                param = words[1]
            execute(instructions[words[0]],words[0], param)

def execute(privileged, instruction,param):
    global acc
    log_message = ""
    if not(privileged):
        log_message=guest+" Executing: "+instruction
        if(param!=None):
            log_message+=" "
            log_message+=param
        print(log_message)
        if(instruction == "add"):
            if(param!=None):
                acc+=int(param)
        if(instruction == "print"):
            print("Accumulator value: "+ str(acc))
        return
    if (privileged):
        if(instruction == "scan_disk"):
            log_message+=vmm+" Trapped privileged instruction 'scan_disk', emulating..."
        if(instruction == "halt"):
            log_message+=vmm+" Trapped privileged instruction 'halt'. Halting guest."
        print(log_message)
        return
if __name__ == "__main__":
    main()