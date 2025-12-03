


def binary_convert(num,bits):
    binary=[]
    temp=2**bits
    num=temp-num
    for i in range (0,bits):
        if num==0:
            for j in range(i,bits):
                binary.append(0)
            break

        if num%2==0:
            binary.append(0)
        else:
            binary.append(1)
        num=num//2
    
    binary.reverse()
    return(binary)
    


    
def convert_to_int(binary_num):
    binary_int = int("".join(map(str, binary_num)))
    return(binary_int)
















def main():
    binary_num1=binary_convert(42,8)
    print(binary_convert(42,8))
    print(convert_to_int(binary_num1))


if __name__=="__main__":
    main()


