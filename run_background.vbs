Set objShell = CreateObject("WScript.Shell")
' Get the directory of this script
scriptDir = CreateObject("Scripting.FileSystemObject").GetParentFolderName(WScript.ScriptFullName)
' Run pythonw.exe with main.py so it runs invisibly
command = Chr(34) & scriptDir & "\venv\Scripts\pythonw.exe" & Chr(34) & " " & Chr(34) & scriptDir & "\main.py" & Chr(34)
' 0 means hide window, false means don't wait for completion
objShell.Run command, 0, False
