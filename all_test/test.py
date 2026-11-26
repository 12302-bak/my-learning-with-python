def zigzag_encode(i):
    # 对应编码过程中的 2 和 1。
    return (i >> 31) ^ (i << 1)

def zigzag_decode(i):
    # 这个稍微有点不太一样，一个一个来。
    # 首先是后面的 -(i & 1) ，就是取当前编码的最低位，正零负一，对应的值也为 0 或者 1。-(0) 当 0 就行，也就是编码过程中的那一长传 0。 -(1) 就是编码过程中的那一长串 1。
    # 前面半部份 (i >> 1)，正常逆向的时候都会理解成将当前编码值先与长串0 或 1 异或后再右移还原。但是此处是先移位然后异或的。之所以这样可以，是跟异或的值有关系，要么全是0，要么全是1。其实完全可以写成 return (i ^ -(i & 1)）>> 1
    return (i >> 1) ^ -(i & 1)

def print_zigzag_results():
    # 打印表头
    print(f"{'Original':>8} | {'Encoded Binary':>16} | {'Encoded Decimal':>16} | {'Decoded':>8}")
    print("-" * 65)

    for i in range(-10, 11):  # 从 -10 到 10 的范围
        encoded = zigzag_encode(i)
        decoded = zigzag_decode(encoded)

        # 将编码后的值转换为二进制字符串（去掉 '0b' 前缀），并填充到至少32位
        encoded_binary = format(encoded, '032b')

        # 打印结果，包括编码后的十进制值
        print(f"{i:>8} | {encoded_binary:>16} | {encoded:>16} | {decoded:>8}")


if __name__ == '__main__':
    print_zigzag_results()