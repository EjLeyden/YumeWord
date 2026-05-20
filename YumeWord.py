#----- imports -----
import themes
import tkinter as tk
from tkinter import filedialog, font
import random

with open("textLines.txt", "r", encoding="utf-8") as file:
    messages = file.read().splitlines()

#----- make screen -----
root = tk.Tk()
root.title("Booker")
root.geometry("800x600")

#----- vaiables -----
style = tk.StringVar(value="Normal")
styleTags = ["titleText", "subtitleText", "headerText", "normalText"]
lastTrigger = [0]
popupTimer = [None]

#----- function for picky eidgets -----
def applyTextStyle(tagName, start, end):
    for tag in styleTags:
        textArea.tag_remove(tag, start, end)
        
    textArea.tag_add(tagName, start, end)

def chooseStyle(selectedStyle):
    tagMap = {
        "Title": "titleText",
        "Subtitle": "subtitleText",
        "Header": "headerText",
        "Normal": "normalText"
    }
    newTag = tagMap[selectedStyle]

    try:
        start = textArea.index("sel.first")
        end = textArea.index("sel.last")

        applyTextStyle(newTag, start, end)
    except tk.TclError:
        pass

# -------- make widgets --------
#container for the window
frame = tk.Frame(root)

#scroll bar
scrollbar = tk.Scrollbar(frame)

#text area
textArea = tk.Text(frame,wrap="word",yscrollcommand=scrollbar.set, font=("Arial", 12))

#status bar
statusBar = tk.Label(root, text="Words: 0",anchor="w")

#toolbar
toolbar = tk.Frame(root, height=50)

#Bold
bold = tk.Button(toolbar, text="B", width=4, font=("Robotica", 14, "bold"))

#italic
italic = tk.Button(toolbar, text="I", width=4, font=("Robotica", 14, "italic"))

#drop down window for text styles
styles = tk.OptionMenu(toolbar, style, "Title", "Subtitle", "Header", "Normal", command=chooseStyle)

redButton= tk.Button(toolbar, width=3, bg="#e0001a", command=lambda: applyTheme(themes.red))
orangeButton= tk.Button(toolbar, width=3, bg="#ff8800", command=lambda: applyTheme(themes.orange))
yellowButton= tk.Button(toolbar, width=3, bg="#eeff00", command=lambda: applyTheme(themes.yellow))
greenButton= tk.Button(toolbar, width=3, bg="#14ec00", command=lambda: applyTheme(themes.green))
blueButton= tk.Button(toolbar, width=3, bg="#00a4e0", command=lambda: applyTheme(themes.blue))
purpleButton= tk.Button(toolbar, width=3, bg="#b300ff", command=lambda: applyTheme(themes.purple))
defaultButton= tk.Button(toolbar, width=3, bg="#ffffff", command=lambda: applyTheme(themes.default))

lover = tk.PhotoImage(file="picture.png")
loverModified = lover.subsample(4,4)
loverLabel = tk.Label(root, image=loverModified, borderwidth=0)
loverLabel.image = loverModified

popupText = tk.Label(root, text="", font=("Arial",9, "bold"))

#-------- fonts/variables --------
#boolean and tag for Bold and Italic text
boldText = font.Font(textArea, textArea.cget("font"))
boldText.configure(weight="bold")
textArea.tag_configure("boldText", font=boldText)
boldMode = False

italicText = font.Font(textArea, textArea.cget("font"))
italicText.configure(slant="italic")
textArea.tag_configure("italicText", font=italicText)
italicMode = [False]

#tags for text styles
textArea.tag_config("titleText", font=("Arial", 24))
textArea.tag_config("subtitleText", font=("Arial", 22))
textArea.tag_config("headerText", font=("Arial", 18))
textArea.tag_config("normalText", font=("Arial", 12))

titleMode = [False]
subtitleMode = [False]
headerMode = [False]
normalMode = [False]

#------- functions ----------
#pretty color function
def applyTheme(theme):
    root.config(bg=theme["bg"])
    toolbar.config(bg=theme["bg"])
    statusBar.config(bg=theme["bg"], fg=theme["fg"])
    frame.config(bg=theme["bg"])
    textArea.config(bg=theme["text_bg"], fg=theme["text_fg"], insertbackground=theme["cursor"])
    scrollbar.config(bg=theme["scrollbar"])
    bold.config(bg=theme["fg"])
    italic.config(bg=theme["fg"])
    styles.config(bg=theme["fg"])

#function to save text files
def saveFile():
    filePath = filedialog.asksaveasfilename(
        defaultextension = ".txt",
        filetypes=[("Text Files", "*.txt")]
    )

    if filePath:
        content = textArea.get("1.0", tk.END)

        with open(filePath, "w") as file:
            file.write(content)

#function to open file
def openFile():
    filePath = filedialog.askopenfilename(
        filetypes=[("Text Files", "*.txt")]
    )

    if filePath:
        with open(filePath, "r", encoding = "utf-8") as file:
            content = file.read()

        textArea.delete("1.0", tk.END)
        textArea.insert(tk.END, content)

#word counter
def updateWordCount(event=None):
    content = textArea.get("1.0", tk.END)
    words = content.split()
    wordCount = len(words)
    statusBar.config(text=f"Words: {wordCount}")

    trigger = 250
    if(wordCount > 0 and wordCount % trigger == 0 and wordCount != lastTrigger[0]):
        lastTrigger[0] = wordCount

        index = (wordCount // trigger) - 1

        chosenMessage = random.choice(messages)

        textBox(chosenMessage)

#makes selected text bold
def toggleTag(tagName, modeVar, button):
    try:
        start = textArea.index("sel.first")
        end = textArea.index("sel.last")

        if tagName in textArea.tag_names("sel.first"):
            textArea.tag_remove(tagName, start, end)
        else:
            textArea.tag_add(tagName, start, end)
    except tk.TclError:
        modeVar[0] = not modeVar[0]

        if modeVar[0]:
            try:
                button.config(relief="sunken")
            except:
                pass
        else:
            try:
                button.config(relief="raised")
            except:
                pass

def makeBold():
    toggleTag("boldText", boldMode, bold)

def makeItalic():
    toggleTag("italicText", italicMode, italic)

#toggles for active typing
def applyTags(event=None):
    styleMap = {
        "Title": "titleText",
        "Subtitle": "subtitleText",
        "Header": "headerText",
        "Normal": "normalText"
    }

    currentStyle = styleMap.get(style.get(), "normalText")

    start = textArea.index("insert-1c")
    end = textArea.index("insert")

    for tag in styleTags:
        textArea.tag_remove(tag,start,end)
    
    textArea.tag_add(currentStyle, start, end)

    if boldMode[0]:
        textArea.tag_add("boldText", "insert-1c", "insert")

    if italicMode[0]:
        textArea.tag_add("italicText", "insert-1c", "insert")


def textBox(message):
    popupText.config(text=message)

    popupText.place(relx=0.76, rely=.52)

    popupText.lift()

    if popupTimer[0]:
        root.after_cancel(popupTimer)

    popupTimer[0] = root.after(10000, popupText.place_forget)

#----- menu -----
menuBar = tk.Menu(root)

fileMenu = tk.Menu(menuBar, tearoff=0)

fileMenu.add_command(label="Save", command=saveFile)

fileMenu.add_command(label="Open", command=openFile)

menuBar.add_cascade(label="File", menu=fileMenu)

root.config(menu=menuBar)

#----- button commands -----
bold.config(command=makeBold)
italic.config(command=makeItalic)

#------- place widgets ------------
toolbar.pack(fill="x", side="top")
frame.pack(expand=True, fill="both")
scrollbar.pack(side="right", fill="y")
textArea.place(relwidth=.75, relheight=1)
statusBar.pack(side="bottom", fill="x")
bold.pack(side="left")
italic.pack(side="left")
styles.pack(side="left")
defaultButton.pack(side="right", fill="x")
purpleButton.pack(side="right", fill="x")
blueButton.pack(side="right", fill="x")
greenButton.pack(side="right", fill="x")
yellowButton.pack(side="right", fill="x")
orangeButton.pack(side="right", fill="x")
redButton.pack(side="right", fill="x")
loverLabel.place(relx=0.76, rely=0.70)

#--------- event ---------
textArea.bind("<KeyRelease>", updateWordCount)
textArea.bind("<KeyRelease>", applyTags, add="+")

#start
root.mainloop()