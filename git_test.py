import random

def main():
    number = random.randint(1, 100)
    attempts = 0
    print("1~100 사이 숫자를 맞춰보세요!")

    while True:
        guess = int(input("숫자 입력: "))
        attempts += 1

        if guess < number:
            print("UP! 더 큰 숫자입니다.")
        elif guess > number:
            print("DOWN! 더 작은 숫자입니다.")
        else:
            print(f"정답! 시도 횟수: {attempts}")
            break

if __name__ == "__main__":
    main()
    