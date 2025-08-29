#Creating function to write multiple lines to file
def createFile(filename,data):
  try:
    with open(filename,"w") as file:
      for line in data:
        file.write(line + "\n")
    print(f'successfully added data to {filename}')
  except Exception as e:
    print(f"Error writing lines to file: {e}")

#Read data from file
def readFile(filename):
  try:
    with open(filename,"r") as file:
      return file.read()
  except FileNotFoundError:
    print(f"Error: File '{filename}' not found.")
    return None

def modify_file_data(filename):
  file_data=readFile(filename)
  print(f'Original data\n {file_data}')
  createFile("output.txt", file_data.upper())
  print(f'Successfully modified {filename} content to output file')

#prompt user to enter file name
filename=input("Enter file name with extension '.txt' (eg 'filename.txt')\n")
#dummy data to be written to file
data=["first text\n","second text\n","third text\n","fourth text\n","fifth text\n"]
createFile(filename, data)
modify_file_data(filename)
