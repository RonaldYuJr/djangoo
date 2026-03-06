class CourseSerializer(serializers.ModelSerializer):
    # Nested read-only field — returns full teacher object on GET
    teacher_details = TeacherSerializer(source='teacher', read_only=True)

    class Meta:
        model = Course
        fields = ['course_id', 'course_name', 'teacher', 'teacher_details']
        read_only_fields = ['course_id']

# On POST/PUT: send teacher (just the ID, e.g., 1)
# On GET: teacher_details returns { teacher_id, teacher_name, department }
