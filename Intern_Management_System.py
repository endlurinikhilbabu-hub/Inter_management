def validate_profile(student):
    issues = []
    
    # 1. Validate Name (Truthiness)
    if 'name' in student:
        name = student['name']
        if not isinstance(name, str) or not name.strip():
            issues.append("Name must be a non-empty string")
    else:
        issues.append("Missing 'name' field")
        
    # 2. Validate CGPA (Comparison)
    if 'cgpa' in student:
        cgpa = student['cgpa']
        if not isinstance(cgpa, (int, float)) or not (0.0 <= cgpa <= 10.0):
            issues.append("CGPA must be a number between 0.0 and 10.0")
    else:
        issues.append("Missing 'cgpa' field")
        
    # 3. Validate Skills (Truthiness)
    if 'skills' in student:
        skills = student['skills']
        if not isinstance(skills, set) or not skills:
            issues.append("Skills must be a non-empty set")
    else:
        issues.append("Missing 'skills' field")
        
    # 4. Validate Email (in + and)
    if 'email' in student:
        email = student['email']
        if not isinstance(email, str) or not ('@' in email and '.' in email):
            issues.append("Email must contain '@' and '.'")
    else:
        issues.append("Missing 'email' field")
        
    # 5. Validate GitHub Projects (Comparison)
    if 'github_projects' in student:
        projects = student['github_projects']
        if not isinstance(projects, int) or projects < 0:
            issues.append("GitHub projects must be 0 or more")
    else:
        issues.append("Missing 'github_projects' field")
        
    return issues

# --- Test Cases ---
test_student = {
    "name": "Alex",
    "cgpa": 8.5,
    "skills": {"Python", "Git"},
    "email": "alex@example.com",
    "github_projects": 3
}

print("Errors:", validate_profile(test_student)) 
# Output should be an empty list [] if everything passes!