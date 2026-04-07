import speedtest
while True:
  choice = input("Enter either 'GO' or 'STOP' to start speed test or stop: ")
  if choice.upper() == 'GO':
    # Initializing the object
    st = speedtest.Speedtest()  
    print("Scanning for the nearest server...")
    st.get_best_server()

    print("Performing Download Test...")
    # This will return speed in bits per second
    down_result = st.download()

    print("Performing Upload Test...")
    up_result = st.upload()

    # Converting bits to Megabits (Mbps)
    download_speed = down_result / 10**6
    upload_speed = up_result / 10**6

    print(f"Success!")
    print(f"Download Speed: {download_speed:.2f} Mbps")
    print(f"Upload Speed: {upload_speed:.2f} Mbps")
  elif choice.upper() == 'STOP':
    print("You are exiting the speedtest")
    print("Have a good day")
    break
  
