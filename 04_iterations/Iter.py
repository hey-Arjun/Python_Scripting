# # >>> mylist = [1,2,3,4,5,6]
# # >>> I = item(mylist)
# # Traceback (most recent call last):
# #   File "<stdin>", line 1, in <module>
# # NameError: name 'item' is not defined. Did you mean: 'iter'?
# # >>> I = iter(mylist)
# # >>> I
# # <list_iterator object at 0x100519960>
# # >>> I.__next__()
# # 1
# # >>> I.__next__()
# # 2
# # >>> I.__next__()
# # 3
# # >>> I.__next__()
# # 4
# # >>> I.__next__()
# # 5
# # >>> I.__next__()
# # 6
# # >>> I.__next__()
# # Traceback (most recent call last):
# #   File "<stdin>", line 1, in <module>
# # StopIteration
# # >>> 


#    list  and file handling (incase of file handling it is deafault but not in list)


# >>> f = open('chai.py')
# >>> iter(f) is f
# True
# >>> iter(f) is f.__iter__()
# True
# >>> myNewList = [1,2,3]
# >>> iter(myNewList) is myNewList
# False