import psutil 

def find_python_process():
    count=0

    print("Python Process")
    print("-"*25)

    for process in psutil.process.iter(["pid","name"]):
        try:
            process_name=process.info["name"]

            if "python" in process_name.lower():
                print(
                    f"PID: {process.info['pid']} |"
                    f"Name: {process_name}"
                )
                count+=1
        except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
            pass
    if count == 0:
        print("No python process found")

    print(f"Total python process found: {count}")
if __name__ == "__main__":
    find_python_process()
