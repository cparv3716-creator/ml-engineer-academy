"""Curated objective-aligned question bank and assessment assembly."""
import json
from build_catalog import ROOT

MCQ = [
('python-introduction','Which action actually runs saved Python source?', ['A Python interpreter executes the file.','Renaming it to .py executes it.','Opening it in an editor executes it.'],0,'An extension identifies a format; execution requires an interpreter. An editor may launch an interpreter as a separate action.'),
('installation-and-environment-setup','A notebook cannot import a package installed by another pip. What should you inspect first?', ['The notebook kernel interpreter and the pip target.','The notebook font.','The variable naming style.'],0,'Each interpreter uses its own environment/search path. Verify sys.executable and use that interpreter with -m pip.'),
('variables','a=[1]; b=a; b.append(2). Which statement is true?', ['a is [1].','a and b refer to the same list [1,2].','append returns the new list.'],1,'Assignment shares the object reference. append mutates that object and returns None.'),
('data-types-and-type-conversion','Which expression distinguishes an absent value from a valid numeric zero?', ['if not value','value == False','value is None'],2,'Zero is falsey and compares equal to False. Identity with None tests the intended absence marker.'),
('operators','What is 11 // 4 and 11 % 4?', ['2 and 3','2.75 and 0','3 and 2'],0,'Floor division yields 2 and the remainder is 3: 11=4×2+3.'),
('conditions','For mutually exclusive ordered ranges, which structure directly selects the first true case?', ['Several independent if blocks.','An if/elif/else chain.','A list literal.'],1,'Independent if blocks may all execute; an if/elif chain stops selecting after the first matching branch.'),
('loops','What values are visited by range(5, 0, -2)?', ['5,3,1','5,3,1,0','0,2,4'],0,'The negative step moves from 5 downward and the stop 0 remains excluded.'),
('strings','Which method removes the exact prefix train_ from train_age?', ['strip("train_")','removeprefix("train_")','split()'],1,'strip treats its argument as a set of end characters and can remove too much. removeprefix matches the exact prefix.'),
('lists','Which expression creates three independent two-element row lists?', ['[[0,0]]*3','[[0,0] for _ in range(3)]','[0,0]*3'],1,'The comprehension creates a new list for every iteration. Repetition shares the one inner list; the last option is flat.'),
('tuples','Which is a valid one-element tuple?', ['(5)','(5,)','[5]'],1,'The comma creates a tuple; parentheses alone just group an expression, and brackets create a list.'),
('sets','Which operation finds entity overlap between train_ids and test_ids?', ['train_ids | test_ids','train_ids - test_ids','train_ids & test_ids'],2,'Intersection contains items present in both sets, the relevant check for forbidden entity overlap.'),
('dictionaries','What does d.get("missing", 0) do when the key is absent?', ['Returns 0 and inserts the key.','Returns 0 without insertion.','Always raises KeyError.'],1,'get is a read operation. setdefault has insertion behavior; d[key] raises on absence.'),
('functions','When is a default parameter expression evaluated?', ['Once when the function definition executes.','Every time the function is called.','Only after the first exception.'],0,'This is why a mutable default can retain state across calls; allocate per call using a None sentinel when appropriate.'),
('comprehensions','How does (x*x for x in values) differ from [x*x for x in values]?', ['Both are lists.','The first is a lazy generator; the second eagerly builds a list.','The first is a NumPy array.'],1,'Parentheses form a generator expression, which yields on consumption and is generally exhausted after traversal.'),
('basic-problem-solving','What is the correct observed mean of [0, None, 6] under an ignore-None contract?', ['2','3','6'],1,'Keep zero and exclude only None: sum 6 divided by observed count 2 is 3.'),
]

CHALLENGES = [
('mutable-default','functions','debugging','def add(x, items=[]): items.append(x); return items\nWhy do add(1) and add(2) share state?','Use def add(x, items=None), allocate items=[] inside when items is None, then append and return. Assert add(1)==[1] and add(2)==[2].','Defaults are evaluated once at definition; the same mutable list is reused.','intermediate'),
('zip-truncation','functions','debugging','mse uses zip(actual,predicted) without a length check. actual=[1,2], predicted=[1]. Why can the result look valid?','zip stops after one pair. Reject unequal lengths and empty input before computing error, or use zip(...,strict=True) plus a nonempty check.','Silent truncation discards an observation, breaking the metric contract.','intermediate'),
('truthy-zero','basic-problem-solving','debugging','clean=[x for x in [0,None,6] if x]. Repair the missingness bug.','Use if x is not None. The corrected result is [0,6] and its observed mean is 3.','Truthiness drops valid zero as well as None.','beginner'),
('nested-alias','lists','debugging','rows=[[0]*2]*3; rows[0][0]=9. Why are all three rows changed?','Use rows=[[0]*2 for _ in range(3)]. Then rows[1][0] stays 0 after changing row 0.','Repetition copied references to a single inner list; a comprehension constructs independent inner lists.','intermediate'),
('loop-progress','loops','debugging','n=3\nwhile n>0:\n    print(n)\nRepair the nonterminating program.','Add n -= 1 inside the loop after printing. It prints 3,2,1 and terminates at n=0.','The condition otherwise never changes; every loop needs a termination argument.','beginner'),
('sort-return','lists','output-prediction','x=[3,1]; y=x.sort(). What are x and y?','x is [1,3]; y is None.','sort mutates in place and returns None. sorted(x) returns a separate list.','intermediate'),
('unpacking','tuples','coding','Implement a function that accepts a two-element shape and returns its cell count; reject nonpositive dimensions.','Unpack rows,cols=shape, check both are positive integers, then return rows*cols. Test (2,3)->6 and reject (0,3) and a three-element shape. Reject bool if strict integer dimensions are required.','Unpacking enforces arity; positivity and integer validation enforce the shape contract.','intermediate'),
('weighted-mean','dictionaries','mathematical','Counts are {a:2,b:3}; their observed group means are 10 and 20. What is the combined mean?','(2*10+3*20)/(2+3)=16.','Each observation receives equal weight; the unweighted mean of group means, 15, overweights the smaller group.','intermediate'),
]


def build():
    bank = []
    for slug,prompt,options,index,explanation in MCQ:
        lid = 'python-'+slug
        bank.append(dict(id=lid+'-mcq',type='mcq',prompt=prompt,options=options,answer=options[index],correctOption=index,explanation=explanation,difficulty='intermediate',lesson=lid,learningObjective=lid+'-apply'))
    for suffix,slug,kind,prompt,answer,explanation,difficulty in CHALLENGES:
        lid = 'python-'+slug
        bank.append(dict(id='challenge-'+suffix,type=kind,prompt=prompt,answer=answer,explanation=explanation,difficulty=difficulty,lesson=lid,learningObjective=lid+'-apply'))
    (ROOT/'quizzes'/'assessment-bank.json').write_text(json.dumps(bank,indent=2)+'\n',encoding='utf-8', newline='\n')
    definitions = []
    for week in range(1,19):
        selected = MCQ[:7] if week==1 else MCQ if week==2 else []
        ids = ['python-'+row[0]+'-mcq' for row in selected]
        if week==2:
            ids += ['challenge-'+row[0] for row in CHALLENGES]
        definitions.append(dict(id=f'week-{week:02d}',type='weekly' if week!=2 else 'cumulative',status='published' if ids else 'planned',questionIds=ids,durationMinutes=45 if week==1 else 75 if week==2 else None,policy='Closed notes first attempt; award 1 point per MCQ and 3 per challenge; require explained corrections. Target 70%; critical invalid-input failures must be repaired.'))
    for mid,rows in [('python-foundations',MCQ[:7]),('python-collections-functions',MCQ[7:])]:
        definitions.append(dict(id='module-'+mid,type='module',status='published',questionIds=['python-'+row[0]+'-mcq' for row in rows],durationMinutes=30,policy='Target 80% plus a working coding exercise with boundary tests.'))
    definitions.append(dict(id='cumulative-foundations',type='cumulative',status='published',questionIds=[item['id'] for item in bank],durationMinutes=90,policy='Use unseen numerical/input variants for a retake. Suggested target 70%; grading policies are not validated certification standards.'))
    (ROOT/'quizzes'/'assessments.json').write_text(json.dumps(dict(schemaVersion='1.0.0',assessments=definitions),indent=2)+'\n',encoding='utf-8', newline='\n')


if __name__ == '__main__':
    build()
