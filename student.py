def delete_student(self, reg_no):
    for s in self.students:
        if s.reg_no == reg_no:
            self.students.remove(s)
            print("Student removed successfully")
            return
    print("Student not found")
