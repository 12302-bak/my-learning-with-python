from enum import Enum, unique


Month = Enum('Month', ('Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'))

print(Month.Jan)


for name, member in Month.__members__.items():
    print(name, '==>', member, ',', member.value)


@unique
class Weekday(Enum):
    Sun = 0
    Mon = 1
    Tue = 2
    Wed = 3
    Thu = 4
    Fri = 5
    Sat = 6


print(Weekday['Sun'].value)
print(Weekday.Thu.value)
print(Weekday(4))

# 可以根据成员名称引用枚举常量，又可以根据value的值获取枚举常量
