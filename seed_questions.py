from database import questions_collection

questions = [
{
"question": "What is 5 + 7?",
"options": ["10","11","12","13"],
"correct_answer": "12",
"difficulty": 0.2,
"topic": "Arithmetic",
"tags": ["addition"]
},
{
"question": "Solve: 12 × 4",
"options": ["36","48","52","44"],
"correct_answer": "48",
"difficulty": 0.3,
"topic": "Arithmetic",
"tags": ["multiplication"]
},
{
"question": "What is 15% of 200?",
"options": ["20","25","30","35"],
"correct_answer": "30",
"difficulty": 0.4,
"topic": "Percentages",
"tags": ["percentage"]
},
{
"question": "Solve: 3² + 4²",
"options": ["25","12","16","20"],
"correct_answer": "25",
"difficulty": 0.5,
"topic": "Algebra",
"tags": ["squares"]
},
{
"question": "If x + 5 = 12, find x",
"options": ["5","6","7","8"],
"correct_answer": "7",
"difficulty": 0.3,
"topic": "Algebra",
"tags": ["equations"]
}
]

questions_collection.insert_many(questions)

print("Questions inserted successfully")