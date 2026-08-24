import schedule,time

def PrintMsg(MSG,Interval):
    print(MSG)
    print(f"every {Interval} seconds.")

def main():

    msg = input("Enter message : ")
    TimeInterval = int(input("Enter interval in seconds : "))

    if (TimeInterval <= 0):
        print("Interval should not be 0 or less than zero")
        msg = input("Enter message : ")

    
    schedule.every(TimeInterval).seconds.do(PrintMsg,msg,TimeInterval)

    while True:
        schedule.run_pending()
        time.sleep(1)



if __name__ == "__main__":
    main()    