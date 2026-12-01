import demo1
def fun2():
    print("I am from Fun 2")
    print(__name__)
demo1.fun1()
# def main():
#     fun2()
# main()
if __name__=="__main__":
    fun2()