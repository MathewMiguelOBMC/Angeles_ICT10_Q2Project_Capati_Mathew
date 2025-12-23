from pyscript import document, display

def show(event=None):

    choice = document.getElementById("clubs").value

    if choice == "Varsity":
        document.getElementById("clubdet").innerText = (
            "Varsity Club\n"
            "Description: Play, Enjoy, Compete.\n"
            "Meeting Time: Daily 5-8 PM\n"
            "Location: Gymnasium\n"
            "Advisor: Mr. Balajadia\n"
            "Category: Athletics\n"
            "Email: Varsity_Club@SCU.edu.ph"
        )
    elif choice == "Music":
        document.getElementById("clubdet").innerText = (
            "Marching Band\n"
            "Description: Play, Enjoy, Perform.\n"
            "Meeting Time: Tuesday 5-6 PM\n"
            "Location: Band Room\n"
            "Advisor: Mr. Yabut\n"
            "Category: Academic\n"
            "Email: Band_Club@@SCU.edu.ph"
        )
    elif choice == "Socsy":
        document.getElementById("clubdet").innerText = (
            "Social Science\n"
            "Description: Learn, Debate, Write.\n"
            "Meeting Time: Friday 4-5 PM\n"
            "Location: Library\n"
            "Advisor: Mr. Nygard\n"
            "Category: Academic\n"
            "Email: SocSci_Club@SCU.edu.ph"
        )
    else:
        document.getElementById("clubdet").innerText = "Please Pick a Club"