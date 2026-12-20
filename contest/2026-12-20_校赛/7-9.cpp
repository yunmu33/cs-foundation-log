#include<bits/stdc++.h>
using namespace std;
struct a
{
    string str;
    int data;
};
int main()
{
    int n;
    cin >> n;
    vector<struct a> p;
    for (int i = 0; i < n; i++)
    {
        string s;
        cin >> s;
        int x;
        cin >> x;
        struct a node;
        node.str = s;
        node.data = x;
        p.push_back(node);
    }

    sort(p.begin(), p.end(), [](struct a x, struct a y) {
        if (x.data == y.data)
            return x.str < y.str;
        else
            return x.data > y.data;
    });

    for (int i = 0; i < n; i++)
        cout << p[i].str << " " << p[i].data << endl;

    return 0;
}
