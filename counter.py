import time 

def main():
    while True:
        for numero in range(1, 11):
            print(numero, flush=True)
            time.sleep(0.5)

        print("===========", flush=True)
        time.sleep(5)


main()