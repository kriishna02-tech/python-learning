# Python Learning

Work through the numbered folders in order, starting with **01_basics**. Add one file per exercise and use **projects** to combine what you've learned.

## Run the first exercise

From the VS Code terminal at the project root:

~~~powershell
.\.venv\Scripts\python.exe .\01_basics\q01_arithmetic.py
~~~

The workspace points the VS Code Python extension to the local virtual environment. To recreate that environment on Windows, run:

~~~powershell
py -3.15 -m venv .venv
~~~

## Optional packages

The core lessons use Python's standard library. Install these packages when you reach the optional NumPy and pandas folders:

~~~powershell
.\.venv\Scripts\python.exe -m pip install numpy pandas
~~~
