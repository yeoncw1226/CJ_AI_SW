def add(a,b):
    return a+b
# from ## import ##할 때, import## 할 때 함수의 단순 복사가 아니라
# 모듈을 처음 불러오면 모듈 최상위 코드를 실행함. 따라서 name == 'main'을 알맞게 사용




class User:
    def __init__(self,name):
        self.name = name 
    def greet(self):
        return f'안녕하세요, {self.name}'


if __name__ == "__main__": # tempFunc.py 직접 실행 시에만 작동하는 코드 
    print(add(16,26))
    print('계산기 프로그램 실행')
    while True:
        a = int(input("첫 번째 숫자 : "))
        b = int(input("두 번째 숫자 : "))
        print(add(a,b))   
        if a==b: break            