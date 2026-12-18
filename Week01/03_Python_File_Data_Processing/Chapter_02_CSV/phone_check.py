import re
phone ='010-1234-5678'
if re.fullmatch(r'010-[0-9]{4}-[0-9]{4}',phone):
    print('정상')
    