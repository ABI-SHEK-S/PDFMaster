from cx_Freeze import setup, Executable

build_exe_options = {
    "packages": [
        "tkinter",
        "PyPDF2",
        "img2pdf",
        "PIL",
        "os"
    ],
    "includes": [
        "tkinter",
        "tkinter.ttk",
        "tkinter.filedialog",
        "tkinter.messagebox"
    ]
}

setup(
    name="PDF Converter",
    version="1.0",
    description="Image to PDF, PDF Splitter and Merger",
    options={"build_exe": build_exe_options},
    executables=[
        Executable("PDF Converter.py", base="Win32GUI")
    ]
)