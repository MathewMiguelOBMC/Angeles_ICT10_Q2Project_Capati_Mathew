from pyscript import document, display

def CalculateGWA (event=None):

    #UNITS FOR SUBJECTS
    UNITS = [1, 2, 3, 4, 5]

    #LISTS OF THE VARIABLES
    Fname = document.getElementById("Fn")
    Lname = document.getElementById("Ln")
    GradesSci = document.getElementById("GradesSci")
    GradesEng = document.getElementById("GradesEng")
    GradesICT = document.getElementById("GradesICT")
    GradesMath = document.getElementById("GradesMath")
    GradesFil = document.getElementById("GradesFil")
    GradesPE = document.getElementById("GradesPE")

    #GWA
    Grades = (float(GradesSci.value) * UNITS[4] +
              float(GradesEng.value) * UNITS[4] +
              float(GradesICT.value) * UNITS[1] +
              float(GradesMath.value) * UNITS[4] +
              float(GradesFil.value) * UNITS[3] +
              float(GradesPE.value) * UNITS[1]) / (UNITS[4] + UNITS[4] + UNITS[4] + UNITS[3] + UNITS[1] + UNITS[1])

    #Display Code 
    display(f"Name: {Fname.value} {Lname.value}", target="OutputName")
    display(f"Science: {GradesSci.value}", target="OutputSci")
    display(f"English: {GradesEng.value}", target="OutputEng")
    display(f"ICT: {GradesICT.value}", target="OutputICT")
    display(f"Math: {GradesMath.value}", target="OutputMath")
    display(f"Fil: {GradesFil.value}", target="OutputFil")
    display(f"PE: {GradesPE.value}", target="OutputPE")
    display(f"GWA: {Grades:.2f}", target="OutputGWA")
    
