from lms import Catalog, Course, RegistrationService, Student, Teacher


def main():
    teacher = Teacher("Sara", "sara@example.edu", "100", "T-04")
    student = Student("Ali", "ali@example.edu", "101", "SE-031", 3)
    course = Course("SEC-532", "Software Design and Architecture", 3, teacher)
    catalog = Catalog([course])
    service = RegistrationService(
        catalog, lambda c: 1500 * c.credits,
        lambda r: print(f"Confirmed {r.course.code} for {r.student.email}"),
    )
    course.publish(teacher, "Cohesion", "Group related responsibilities together.")
    print("Instructor:", teacher.contact())
    record = service.enroll(student, course.code)
    print(f"Fee: PKR {record.fee} | Credits: {service.credits_for(student)}")
    for lesson in service.lessons_for(student, course.code):
        print(f"{lesson.title}: {lesson.content}")
    service.drop(student, course.code)
    print("Credits after dropping:", service.credits_for(student))


if __name__ == "__main__":
    main()
