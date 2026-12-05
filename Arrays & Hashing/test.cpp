#include <iostream>
#include <vector>
#include <unordered_map>
#include <unordered_set>
#include <algorithm>
#include <string>

using namespace std;

class animal {
protected:
    int weight;
    string type;
public:
    animal(int weight, string type){
        this->weight=weight;
        this->type=type;

    }
    virtual void speak(){
        cout<<"I am animal of "<<this->type<<"."<<endl;
    }
    int getWeight(){
        return this->weight;
    }
   
};

class dog: public animal{
    string breed;
    public:
    dog(int weight, string type, string breed):animal(weight, type), breed{breed}{
        
    }
    void speak(){
        cout<<"woof woof "<<this->type<<" "<<this->breed<<endl;
    }
};

int main(){
    animal dogo(100, "dog");
    dogo.speak(); 
    cout<<dogo.getWeight()<<endl;   
    dog dogo2(300, "dog2", "Rockey");
    dogo2.speak();
    cout<<dogo2.getWeight()<<endl;


}