from pyscript import document

def check_grade(event):
    # Get value from input field
    score = document.getElementById("score").value

    # Check if input is empty
    if score == "":
        document.getElementById("message").innerText = "Please enter a score first."
        document.getElementById("result").innerText = ""
        return

    # Convert input to integer
    score = int(score)

    # Check if score is within valid range
    if score < 0 or score > 100:
        document.getElementById("message").innerText = "Score must be between 0 and 100."
        document.getElementById("result").innerText = ""
        return

    # Determine grade using conditional statements
    if score >= 90:
        grade = "A"
        remark = "Excellent! Perfect result."
    elif score >= 80:
        grade = "B"
        remark = "Very good! Keep it up."
    elif score >= 75:
        grade = "C"
        remark = "Passed. You did well."
    else:
        grade = "F"
        remark = "Failed. Study harder."

    # Display final result
    document.getElementById("result").innerText = "Your Grade: " + grade
    document.getElementById("message").innerText = remark





