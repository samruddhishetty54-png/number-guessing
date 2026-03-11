class Student
{
    String name;
    String usn;
    int age;
    Student(String name,String usn,int age)
    {
        this.name=name;
        this.usn=usn;
        this.age=age;

    }
    void display()
    {
        System.out.println("Name:"+name);
        System.out.println("USN:"+usn);
        System.out.println("AGE:"+age);

    }
}
class Main{
    public static void main(String[]args)
    {
        Student s1=new Student("samrudhi","4sf24",19);
        s1.display();
    }
    
}