class SR:
    def rev(s, st):
        return " ".join(st.split()[::-1])


print(SR().rev(input()))