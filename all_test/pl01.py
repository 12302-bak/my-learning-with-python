import sys
import types

print("Hello, World!")

import inspect

# Chain().users('michael').repos

class Chain(object):

    def __init__(self, path=''):
        self.__path = path

    def __getattr__(self, item):
        if item == 'users':     # item 暂时我还不能动态判断是否是方法或者属性，只能写死判断
            return lambda value: Chain('%s/%s/%s' % (self.__path, item, value))
        return Chain('%s/%s' % (self.__path, item))

    def __str__(self):
        return self.__path

    def users1(self, name):
        pass
        # return Chain('%s/%s/%s' % (self.__path, sys._getframe().f_code.co_name, name))

    __repr__ = __str__


print(Chain().users('michael').repos)


class Chain1(object):

    def __init__(self, path=''):
        self.__path = path

    def __getattr__(self, item):
        return Chain1('%s/%s' % (self.__path, item))

    def __call__(self, name):
        return Chain1('%s/%s' % (self.__path, name))

    def __str__(self):
        return self.__path

    __repr__ = __str__


print(Chain1().users('michael').repos)
