with open("ClientSheet.txt", "a+") as file:
    file.seek(0)
    if file.read() == "":
        file.write("Company - Client - Partner - TimeStart - TimeEnd - Pay(Hourly)\n")

def validtimeinput(i):
    while True:
        check = input(i)
        splittime = check.split(":")
        if len(splittime) < 2:
            print("Invalid input. Please try again.")
            continue
        if ":" not in check or len(check) > 5 or len(check) < 4 or not splittime[0].isdigit() or not splittime[1].isdigit() or int(splittime[0]) > 23 or int(splittime[1]) > 59 or len(splittime[0]) > 2 or len(splittime[1]) != 2:
            print("Invalid input. Please try again.")
            continue
        else:
            return check

def validnameinput(i):
    while True:
        check = input(i)
        if not check.replace(" ", "").isalpha():
            print("Invalid input. Please try again.")
        else:
            return check.title()

def validnumberinput(i):
    while True:
        decimalcheck = 0
        invalidcheck = 0
        check = input(i)
        if check.isdigit():
            return check
        elif check.strip() == "":
            print("Invalid input. Please try again.")
            continue
        else:
            for char in check:
                if not char.isdigit():
                    invalidcheck += 1
                    if char == ".":
                        decimalcheck += 1
            if invalidcheck == 1 and decimalcheck == 1:
                if check[-1] == "." or check[0] == ".":
                    print("Invalid input. Please try again.")
                    continue
                elif i == pay:
                    splitnumber = check.split(".")
                    if len(splitnumber[1]) > 2 or len(splitnumber[1]) < 2:
                        print("Invalid input. Please try again.")
                        continue
                    else:
                        return check
                else:
                    return check
            elif invalidcheck > 0:
                print("Invalid input. Please try again.")
                continue
            else:
                return check

def validyesornoinput(i):
    while True:
        check = input(i)
        check = check.capitalize()
        if check == "Yes":
            return check
        elif check == "No":
            return check
        else:
            print("Invalid input. Please try again.")

def clienttrackeroptions():
    print("1: View previous records \n2: Edit previous records \n3: Log new client \n4: Close")
    options = ("Please enter '1', '2', '3' or '4' to proceed: ")
    options = validnumberinput(options)
    return options

with open("ClientSheet.txt", "r") as file:
    lines = file.readlines()

entryno = 0
if len(lines) > 1:
    lastline = lines[-1].strip()
    splitline = lastline.split(".")
    currententry = splitline[0]
    if currententry.isdigit():
        entryno = int(currententry)


print("~ Welcome to Client Tracker ~ \nWhat would you like to do:")
while True:
    option = clienttrackeroptions()
    if option == "1":
        if len(lines) == 1:
            print("There are no clients currently stored.")
            restart = input("Press enter to go back to options. ")
        else:
            with open("ClientSheet.txt", "r") as file:
                file.seek(0)
                print(file.read().strip())
                restart = input("Press enter to go back to options. ")

    if option == "2":
        def editentries(i):
            if i == "Company":
                selectedentrysplit.pop(0)
                selectedentrysplit.insert(0,f"{entrynumber}. {company}")
            if i == "Client":
                selectedentrysplit.pop(1)
                selectedentrysplit.insert(1,f"{entrynumber}. {client}")
            if i == "Partner":
                selectedentrysplit.pop(2)
                selectedentrysplit.insert(2,f"{entrynumber}. {partner}")
            if i == "Timestart":
                selectedentrysplit.pop(3)
                selectedentrysplit.insert(3,f"{entrynumber}. {start}")
            if i == "Timeend":
                selectedentrysplit.pop(4)
                selectedentrysplit.insert(4,f"{entrynumber}. {end}")
            if i == "Pay":
                selectedentrysplit.pop(5)
                selectedentrysplit.insert(5,f"{entrynumber}. {pay}")
            with open("ClientSheet.txt", "r") as file:
                lines = file.readlines()
            lines.pop(entrynumber)
            newline = " - ".join(selectedentrysplit) + "\n"
            lines.insert(entrynumber, newline)
            with open("ClientSheet.txt", "w") as file:
                file.write("".join(lines))
            print("Edit Successfully made\nWhat would you like to do:")

        with open("ClientSheet.txt", "r") as file:
            file.seek(0)
            lines = file.readlines()

        entries = lines[1:]
        for i in entries:
            print(i.strip())
        while True:
            entrynumberinput = input(("Please select the number of the entry you would like to edit: "))
            if not entrynumberinput.isdigit():
                print("Invalid entry. Please try again.")
                continue
            entrynumber = int(entrynumberinput)
            if entrynumber < 1 or entrynumber > len(entries):
                print("Invalid entry. Please try again.")
                continue
            break
        selectedentry = entries[entrynumber - 1].strip()
        selectedentrysplit = selectedentry.split(" - ")
        print("Company - Client - Partner - TimeStart - TimeEnd - Pay(Hourly)")
        print(selectedentry[2:].strip())
        while True:
            caterogryedit = ("Which part of the entry would you like to edit? [Company, Client, Partner, TimeStart, TimeEnd or Pay] ")
            caterogryedit = validnameinput(caterogryedit)
            validcategories = ["Company", "Client", "Partner", "TimeStart", "TimeEnd", "Pay"]
            if caterogryedit not in validcategories:
                print("Invalid category. Please try again.")
                continue
            else:
                break

        if caterogryedit.capitalize().strip() == "Company":
            company = ("Enter the name of the company. ")
            company = validnameinput(company)
            editentries(company)
        if caterogryedit.capitalize().strip() == "Client":
            client = ("Enter the name of the client. ")
            client = validnameinput(client)
            editentries(client)
        if caterogryedit.capitalize().strip() == "Partner":
            partner = ("Who did you work with? ")
            partner = validnameinput(partner)
            editentries(partner)
        if caterogryedit.capitalize().strip() == "Timestart":
            start = ("What time did you begin work with the client? [24 Hour Time] ")
            start = validtimeinput(start)
            editentries(start)
        if caterogryedit.capitalize().strip() == "Timeend":
            end = ("What time did you end work with the client? [24 Hour Time] ")
            end = validtimeinput(end)
            editentries(end)
        if caterogryedit.capitalize().strip() == "Pay":
            pay = ("What time did you end work with the client? [24 Hour Time] ")
            pay = validnumberinput(pay)
            editentries(pay)

    if option == "3":
        entryno += 1
        with open("ClientSheet.txt", "a") as file:
            file.write(f"{entryno}. ")
        company = ("Enter the name of the company. ")
        company = validnameinput(company)
        pay = ("Enter hourly pay. £")
        pay = validnumberinput(pay)
        client = ("Enter the name of the client. ")
        client = validnameinput(client)
        question = ("Did you work with anyone? [Yes or No] ")
        question = validyesornoinput(question)
        if question == "Yes":
            partner = ("Who did you work with? ")
            partner = validnameinput(partner)
        start = ("What time did you begin work with the client? [24 Hour Time] ")
        start = validtimeinput(start)
        end = ("What time did you finish work with the client? [24 Hour Time] ")
        end = validtimeinput(end)
        with open("ClientSheet.txt", "a") as file:
            file.write(f"{company} - {client} - ")
            if question == "Yes":
                file.write(f"{partner} - ")
            else:
                file.write(f"No one - ")
            file.write(f"{start} - {end} - £{pay}\n")
        print("Client successfully logged\nWhat would you like to do:")

    if option == "4":
        print("Thank you for using!")
        break