def modify_file(input_file, output_file):
    try:
      
        with open(input_file, "r") as infile:
            content = infile.read()
        
        modified_content = content.upper()
        
        
        with open(output_file, "w") as outfile:
            outfile.write(modified_content)
        
        print(f"✅ File '{input_file}' has been modified and saved as '{output_file}'.")
    
    except FileNotFoundError:
        print(f"❌ Error: The file '{input_file}' was not found.")
    except Exception as e:
        print(f"⚠️ An error occurred: {e}")
modify_file("input.txt", "output.txt")
