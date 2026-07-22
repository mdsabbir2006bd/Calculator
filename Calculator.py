from pyscript import document

def append_val(event):
    display = document.getElementById("display")
    val = event.target.value
    display.value += val

def clear_display(event):
    display = document.getElementById("display")
    display.value = ""

def calculate(event):
    display = document.getElementById("display")
    try:
        # Python-এর মাধ্যমে গাণিতিক হিসাব সম্পন্ন করা
        result = eval(display.value)
        display.value = str(result)
    except Exception:
        display.value = "Error"