audit = {"known": 3,"pending": 2,"unobserved": 15}
print("coverage", audit["known"], "/", sum(audit.values()))
case = {"input_correction":"available","review_owner":"human-review-team"}
print(case["input_correction"],bool(case["review_owner"]))
