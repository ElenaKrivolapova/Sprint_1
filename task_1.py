s = '1h 45m,360s,25m,30m 120s,2h 60s'
s = s.replace(',', ' ').split()
minutes = 0

for i in s:
    if 'h' in i:
        minutes += int(i.replace('h', '')) * 60
    if 'm' in i:
        minutes += int(i.replace('m', ''))
    if 's' in i:
        minutes += int(i.replace('s', '')) // 60

print(minutes)