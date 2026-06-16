int <iostream>
using namespace std;
class Student {
    public:
    int a, b;
    void input(){
        cout << "Input number 1-9 for a: ";
        cin >> a;
        cout << "Input number 1-9 for b: ";
        cin >> b;
    }
    int getSum(){
        return a + b;
    }
};
int main(){
    Student s;
    s.input();
    cout << "Sum is: " << s.getSum() << endl;
}