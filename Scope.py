# a = 0
# def parent():
#     def confusion():
#         return sum

#     return confusion()

# print(parent())



def parent():
    def confusion():
        a = 10
        print(a)
        return a

    return confusion()

print(parent())