#!/usr/bin/python

"""

当用户定一个 `class User(Model)`时，python解释器首先在当前类User的定义中查找metaclass，如果没有找到，就继续在父类Model类中查找metaclass，
找到了，就使用父类定义的metaclass的ModelMetaclass来创建User类，也就是说，metaclass可以隐式地继承到子类，但子类自己却感觉不到

在ModelMetaclass中，做了以下操作
1，排除掉对Model类的修改
2，在当前类（比如User）中找到定义类的所有属性，如果找到一个Field属性，就把它保存到__mappings__的dict中，同时从类属性中删除该Field属性，否则，容易造成运行时错误，（实例属性会覆盖类的同名属性）
3，把表明保存到__table__ 中，这里简化为表明默认为类名。

"""


class Field(object):

    def __init__(self, name, column_type):
        print('Field __init__')
        self.name = name
        self.column_type = column_type

    def __str__(self):
        print('Field __str__')
        return '<%s:%s>' % (self.__class__.__name__, self.name)


class StringField(Field):

    def __init__(self, name):
        print('String Field __init__')
        super(StringField, self).__init__(name, 'varchar(100)')


class IntegerField(Field):

    def __init__(self, name):
        print('Integer Field __init__')
        super(IntegerField, self).__init__(name, 'bigint')


class ModelMetaclass(type):

    def __new__(cls, name, bases, attrs):
        print('working')
        if name == 'Model':
            return type.__new__(cls, name, bases, attrs)
        print('Found model: %s' % name)
        mappings = dict()
        for k, v in attrs.items():
            if isinstance(v, Field):
                print('Found mapping: %s ==> %s' % (k, v))
                mappings[k] = v
        for k in mappings.keys():
            attrs.pop(k)
        attrs['__mappings__'] = mappings # 保存属性和列的映射关系
        attrs['__table__'] = name # 假设表名和类名一致
        return type.__new__(cls, name, bases, attrs)


class Model(dict, metaclass=ModelMetaclass):

    def __init__(self, **kw):
        print('begin')
        super(Model, self).__init__(**kw)
        print('stop')

    def __getattr__(self, key):
        print('Model __getter__')
        try:
            return self[key]
        except KeyError:
            raise AttributeError(r"'Model' object has no attribute '%s'" % key)

    def __setattr__(self, key, value):
        print('Model __setter__')
        self[key] = value

    def save(self):
        print('Model save')
        fields = []
        params = []
        args = []
        for k, v in self.__mappings__.items():
            fields.append(v.name)
            params.append('?')
            args.append(getattr(self, k, None))
        sql = 'insert into %s (%s) values (%s)' % (self.__table__, ','.join(fields), ','.join(params))
        print('SQL: %s' % sql)
        print('ARGS: %s' % str(args))


class User(Model):
    # 定义类的属性到列的映射：
    id = IntegerField('id')
    name = StringField('username')
    email = StringField('email')
    password = StringField('password')


u = User(id=12345, name='Michael', email='test@orm.org', password='my-pwd')
u.save()
