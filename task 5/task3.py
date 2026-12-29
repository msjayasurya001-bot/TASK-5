import pandas as pd
import os
from data import data
import matplotlib.pyplot as plt


file = "students.xlsx"
total_file = "total.xlsx"

if not os.path.exists(file):

    df = pd.DataFrame(data)
    df.to_excel(file, index=False)


def calculate():

    df = pd.read_excel(file)

    subjects = ["Tamil", "English", "Maths", "Science", "Computer"]

    df["Total"] = df[subjects].sum(axis=1)

    df["Result"] = df[subjects].apply(
        lambda row: "PASS" if all(row >= 35) else "FAIL",
        axis=1
    )

    result = df[["ID", "Name", "Total", "Result"]]

    result.to_excel(total_file, index=False)
def insert():

    df = pd.read_excel(file)

    sid = int(input("Enter ID: "))

    if sid in df["ID"].values:
        print("ID Already Exists")
        return

    name = input("Enter Name: ")
    dept = input("Enter Department: ")
    age = int(input("Enter Age: "))
    tamil = int(input("Enter Tamil Mark: "))
    english = int(input("Enter English Mark: "))
    maths = int(input("Enter Maths Mark: "))
    science = int(input("Enter Science Mark: "))
    computer = int(input("Enter Computer Mark: "))

    marks = [tamil, english, maths, science, computer]

    if any(mark < 0 or mark > 100 for mark in marks):
        print("Invalid Marks! Enter marks between 0 and 100")
        return

    new_data = pd.DataFrame([{
        "ID": sid,
        "Name": name,
        "Age": age,
        "Department": dept,
        "Tamil": tamil,
        "English": english,
        "Maths": maths,
        "Science": science,
        "Computer": computer
    }])

    df = pd.concat([df, new_data], ignore_index=True)

    df = df.sort_values(by="ID").reset_index(drop=True)
    df.to_excel(file, index=False)

    calculate()

    print("Student Inserted Successfully!")


# View
def view():

    df = pd.read_excel(file)

    print("\n1. View All")
    print("2. View Single")

    ch = input("Enter Choice: ")

    if ch == "1":

        print(df.to_string(index=False))

    elif ch == "2":

        sid = int(input("Enter ID: "))

        result = df[df["ID"] == sid]

        if not result.empty:
            print(result.to_string(index=False))
        else:
            print("Student Not Found")


# Update
def update():

    df = pd.read_excel(file)

    sid = int(input("Enter ID: "))

    if sid not in df["ID"].values:
        print("Student Not Found")
        return

    print("\n1. Update Name")
    print("2. Update Department")
    print("3. Update Marks")

    ch = input("Enter Choice: ")

    if ch == "1":

        name = input("Enter New Name: ")
        df.loc[df["ID"] == sid, "Name"] = name

    elif ch == "2":

        dept = input("Enter New Department: ")
        df.loc[df["ID"] == sid, "Department"] = dept

    elif ch == "3":

        print("\n1. Tamil")
        print("2. English")
        print("3. Maths")
        print("4. Science")
        print("5. Computer")

        sub = input("Select Subject: ")

        subjects = {
            "1": "Tamil",
            "2": "English",
            "3": "Maths",
            "4": "Science",
            "5": "Computer"
        }

        if sub not in subjects:
            print("Invalid Subject")
            return

        mark = int(input("Enter New Mark: "))

        if mark < 0 or mark > 100:
            print("Invalid Mark")
            return

        df.loc[df["ID"] == sid, subjects[sub]] = mark

    else:
        print("Invalid Choice")
        return

    df.to_excel(file, index=False)

    calculate()

    print("Student Updated Successfully!")


# Delete
def delete():

    df = pd.read_excel(file)

    sid = int(input("Enter ID: "))

    if sid not in df["ID"].values:
        print("Student Not Found")
        return

    df = df[df["ID"] != sid]

    df.to_excel(file, index=False)

    calculate()

    print("Student Deleted Successfully!")

def enter_marks():

    df = pd.read_excel(file)

    sid = int(input("Enter Student ID: "))

    if sid not in df["ID"].values:
        print("Student Not Found")
        return

    print("Enter 5 Subject Marks")

    tamil = int(input("Tamil: "))
    english = int(input("English: "))
    maths = int(input("Maths: "))
    science = int(input("Science: "))
    computer = int(input("Computer: "))

    marks = [tamil, english, maths, science, computer]

    if any(mark < 0 or mark > 100 for mark in marks):
        print("Invalid Marks")
        return

    df.loc[df["ID"] == sid, "Tamil"] = tamil
    df.loc[df["ID"] == sid, "English"] = english
    df.loc[df["ID"] == sid, "Maths"] = maths
    df.loc[df["ID"] == sid, "Science"] = science
    df.loc[df["ID"] == sid, "Computer"] = computer

    df.to_excel(file, index=False)

    calculate()

    print("Marks Entered Successfully!")
# View Total
def view_total():

    calculate()

    df = pd.read_excel(total_file)

    print("\nSTUDENT TOTAL MARKS")

    print(df[["ID", "Name", "Total"]].to_string(index=False))

def view_result():

    calculate()

    df = pd.read_excel(total_file)

    print("\nSTUDENT RESULTS")

    print(df[["ID", "Name", "Total", "Result"]].to_string(index=False))



import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Polygon


def show_flowchart():

    import matplotlib.pyplot as plt
    from matplotlib.patches import FancyBboxPatch

    fig, ax = plt.subplots(figsize=(12, 14))

    ax.set_xlim(0, 12)
    ax.set_ylim(0, 18)
    ax.axis("off")

    def box(x, y, text, color="lightblue"):
        shape = FancyBboxPatch(
            (x, y), 4, 0.8,
            boxstyle="round,pad=0.1",
            facecolor=color,
            edgecolor="black"
        )
        ax.add_patch(shape)
        ax.text(x+2, y+0.4, text,
                ha="center", va="center", fontsize=10)

    def arrow(x1, y1, x2, y2):
        ax.annotate(
            "",
            xy=(x2, y2),
            xytext=(x1, y1),
            arrowprops=dict(arrowstyle="->")
        )

    box(4, 16.5, "START", "lightgreen")
    box(4, 15, "Display Main Menu")
    box(4, 13.5, "Enter Choice")

    arrow(6, 16.5, 6, 15.8)
    arrow(6, 15, 6, 14.3)

    box(0.5, 11, "Insert / View")
    box(4, 11, "Update / Delete")
    box(7.5, 11, "Total / Result")
    box(4, 9, "Charts / Flowchart")

    arrow(6, 13.5, 2.5, 11.8)
    arrow(6, 13.5, 6, 11.8)
    arrow(6, 13.5, 9.5, 11.8)
    arrow(6, 13.5, 6, 9.8)

    box(0.5, 7, "Read / Modify Excel")
    box(4, 7, "Calculate / Display")
    box(7.5, 7, "Generate Charts")

    arrow(2.5, 11, 2.5, 7.8)
    arrow(6, 11, 6, 7.8)
    arrow(9.5, 11, 9.5, 7.8)
    arrow(6, 9, 6, 7.8)

    box(4, 5, "Return to Main Menu", "orange")
    arrow(2.5, 7, 6, 5.8)
    arrow(6, 7, 6, 5.8)
    arrow(9.5, 7, 6, 5.8)

    box(4, 3.5, "Exit?", "lightyellow")
    box(4, 1.5, "THANK YOU - END", "lightgreen")

    arrow(6, 5, 6, 4.3)
    arrow(6, 3.5, 6, 2.3)

    plt.title(
        "STUDENT MANAGEMENT SYSTEM - COMMON FLOWCHART",
        fontsize=14,
        fontweight="bold"
    )

    plt.tight_layout()
    plt.show()

# Charts

def charts():

    while True:

        calculate()

        df = pd.read_excel(file)

        subjects = ["Tamil", "English", "Maths",
                    "Science", "Computer"]

        df["Total"] = df[subjects].sum(axis=1)
        df["Average"] = df[subjects].mean(axis=1)
        df["Pass Count"] = (df[subjects] >= 35).sum(axis=1)
        df["Fail Count"] = (df[subjects] < 35).sum(axis=1)

        df["Result"] = df[subjects].apply(
            lambda row: "PASS" if all(row >= 35) else "FAIL",
            axis=1
        )

        df = df.sort_values("Total", ascending=False)

        print("\n===== STUDENT CHARTS =====")

        print("\n3. SUBJECT PASS COUNT")
        print("1. Tamil Pass Count")
        print("2. English Pass Count")
        print("3. Maths Pass Count")
        print("4. Science Pass Count")
        print("5. Computer Pass Count")

        print("\n4. STUDENT COMPARISON")
        print("6. Top 5 Students")
        print("7. Top 10 Students")
        print("8. Bottom 5 Students")
        print("9. Bottom 10 Students")
        print("10. First Rank Student")
        print("11. Second Rank Student")
        print("12. Third Rank Student")
        print("13. Student-wise Total Marks")
        print("14. Student-wise Average Marks")
        print("15. Student Ranking")

        print("\n5. PERFORMANCE ANALYSIS")
        print("16. Excellent Performers")
        print("17. Good Performers")
        print("18. Average Performers")
        print("19. Poor Performers")
        print("20. Consistent Performers")
        print("21. Weak Performers")
        print("22. Students Passing All Subjects")
        print("23. Students Failing One Subject")
        print("24. Students Failing Multiple Subjects")
        print("25. Students Scoring Full Marks")

        print("26. Back")

        ch = input("\nEnter Choice: ")

        # SUBJECT PASS COUNT

        if ch in ["1", "2", "3", "4", "5"]:

            subject = subjects[int(ch) - 1]

            passed = (df[subject] >= 35).sum()
            failed = (df[subject] < 35).sum()

            plt.bar(["PASS", "FAIL"], [passed, failed])
            plt.title(subject + " Pass Count")
            plt.ylabel("Number of Students")
            plt.show()

        # STUDENT COMPARISON

        elif ch in ["6", "7"]:

            n = 5 if ch == "6" else 10
            result = df.head(n)

            plt.bar(result["Name"], result["Total"])
            plt.title("Top " + str(n) + " Students")
            plt.xlabel("Student Name")
            plt.ylabel("Total Marks")
            plt.xticks(rotation=45)
            plt.tight_layout()
            plt.show()

        elif ch in ["8", "9"]:

            n = 5 if ch == "8" else 10
            result = df.tail(n).sort_values("Total")

            plt.bar(result["Name"], result["Total"])
            plt.title("Bottom " + str(n) + " Students")
            plt.xlabel("Student Name")
            plt.ylabel("Total Marks")
            plt.xticks(rotation=45)
            plt.tight_layout()
            plt.show()

        elif ch in ["10", "11", "12"]:

            rank = int(ch) - 9
            result = df.iloc[rank - 1]

            plt.bar(
                [result["Name"]],
                [result["Total"]]
            )

            plt.title(str(rank) + " Rank Student")
            plt.ylabel("Total Marks")
            plt.show()

        elif ch == "13":

            plt.bar(df["Name"], df["Total"])
            plt.title("Student-wise Total Marks")
            plt.ylabel("Total Marks")
            plt.xticks(rotation=45)
            plt.tight_layout()
            plt.show()

        elif ch == "14":

            plt.bar(df["Name"], df["Average"])
            plt.title("Student-wise Average Marks")
            plt.ylabel("Average Marks")
            plt.xticks(rotation=45)
            plt.tight_layout()
            plt.show()

        elif ch == "15":

            df["Rank"] = df["Total"].rank(
                ascending=False, method="min"
            )

            plt.bar(df["Name"], df["Rank"])
            plt.title("Student Ranking")
            plt.ylabel("Rank")
            plt.xticks(rotation=45)
            plt.tight_layout()
            plt.show()

        # PERFORMANCE ANALYSIS

        elif ch in ["16", "17", "18", "19"]:

            conditions = {
                "16": df["Average"] >= 90,
                "17": (df["Average"] >= 70) & (df["Average"] < 90),
                "18": (df["Average"] >= 50) & (df["Average"] < 70),
                "19": df["Average"] < 50
            }

            names = df[conditions[ch]]

            plt.bar(names["Name"], names["Average"])
            plt.title("Performance Analysis")
            plt.ylabel("Average Marks")
            plt.xticks(rotation=45)
            plt.tight_layout()
            plt.show()

        elif ch == "20":

            consistent = df[
                (df[subjects].max(axis=1) -
                 df[subjects].min(axis=1)) <= 15
            ]

            plt.bar(consistent["Name"], consistent["Average"])
            plt.title("Consistent Performers")
            plt.ylabel("Average Marks")
            plt.xticks(rotation=45)
            plt.tight_layout()
            plt.show()

        elif ch == "21":

            weak = df[df["Fail Count"] >= 2]

            plt.bar(weak["Name"], weak["Fail Count"])
            plt.title("Weak Performers")
            plt.ylabel("Failed Subjects")
            plt.xticks(rotation=45)
            plt.tight_layout()
            plt.show()

        elif ch in ["22", "23", "24"]:

            if ch == "22":
                result = df[df["Fail Count"] == 0]
                title = "Students Passing All Subjects"

            elif ch == "23":
                result = df[df["Fail Count"] == 1]
                title = "Students Failing One Subject"

            else:
                result = df[df["Fail Count"] >= 2]
                title = "Students Failing Multiple Subjects"

            plt.bar(result["Name"], result["Fail Count"])
            plt.title(title)
            plt.ylabel("Failed Subjects")
            plt.xticks(rotation=45)
            plt.tight_layout()
            plt.show()

        elif ch == "25":

            full = df[(df[subjects] == 100).any(axis=1)]

            plt.bar(full["Name"], full["Total"])
            plt.title("Students Scoring Full Marks")
            plt.ylabel("Total Marks")
            plt.xticks(rotation=45)
            plt.tight_layout()
            plt.show()

        elif ch == "26":
            break

        else:
            print("Invalid Choice")

# Main Program

calculate()

while True:

    print("\n===== STUDENT MANAGEMENT SYSTEM =====")

    print("1. Insert")
    print("2. View")
    print("3. Update")
    print("4. Delete")
    print("5. View Total Marks")
    print("6. View Result")
    print("7. Charts")
    print("8. Flowchart")
    print("9. Exit")

    ch = input("Enter Choice: ")

    if ch == "1":
        insert()

    elif ch == "2":
        view()

    elif ch == "3":
        update()

    elif ch == "4":
        delete()

    elif ch == "5":
        view_total()

    elif ch == "6":
        view_result()

    elif ch == "7":
        charts()

    elif ch == "8":
        show_flowchart()

    elif ch == "9":
        print("Thank You!")
        break

    else:
        print("Invalid Choice")