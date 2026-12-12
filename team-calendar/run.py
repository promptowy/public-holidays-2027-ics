"""Shared working days across calendars"""
import sys, csv, re, json, datetime, collections
from pathlib import Path
from fractions import Fraction
from decimal import Decimal

def require(test, message):
    if not test:
        raise ValueError(message)

def number(s, minimum=1, maximum=1000000):
    require(s.isascii() and s.isdigit() and minimum<=int(s)<=maximum, 'Integer out of range: '+s)
    return int(s)

def clean(s):
    require(re.fullmatch('[a-zA-Z0-9][a-zA-Z0-9._-]{0,80}',s), 'Use plain identifiers only')
    return s

def run(rows):

    date=datetime.date.fromisoformat
    start,end=map(date,rows[0][1:3])
    days=(end-start).days+1
    require(1<=days<=366 and len(rows)<=30,'Range or team count outside limits')
    teams={}
    for name,a,b,week,closures in rows:
        require((date(a),date(b))==(start,end) and clean(name) not in teams,'Inconsistent dates or duplicate team')
        teams[name]=set(number(d,1,7) for d in week.split('|')),set(map(date,closures.split('|'))) if closures else set()
    yield ['date',*teams,'all_open']
    totals=[0]*(len(teams)+1)
    for i in range(days):
        d=start+datetime.timedelta(days=i)
        flags=[int(d.isoweekday() in w and d not in c) for w,c in teams.values()]
        flags.append(int(all(flags)))
        yield [d,*flags]
        totals=[x+y for x,y in zip(totals,flags)]
    yield ['TOTAL',*totals]

FIELDS='team,start,end,weekdays,closed_dates'

if __name__ == '__main__':
    source = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('example.csv')
    try:
        with source.open(encoding='utf-8-sig',newline='') as stream:
            reader=csv.reader(stream)
            require(next(reader,[])==FIELDS.split(','),'Expected columns: '+FIELDS)
            rows=list(reader)
        require(0<len(rows)<=10000,'Expected 1 to 10000 rows')
        require(all(len(r)==len(FIELDS.split(',')) for r in rows),'Incorrect column count')
        results=list(run(rows))
        sys.stdout.reconfigure(encoding='utf-8')
        writer=csv.writer(sys.stdout,lineterminator='\n')
        writer.writerows(results)
    except (OSError,ValueError,csv.Error,ArithmeticError) as err:
        sys.exit('Input error: '+str(err))
