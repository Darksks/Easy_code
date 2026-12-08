def print_reverse(s):

    if not s:
        return
    print_reverse(s[1:])
    print(s[0])
print_reverse("hello")
