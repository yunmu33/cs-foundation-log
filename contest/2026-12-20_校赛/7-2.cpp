#include<bits/stdc++.h>
using namespace std;
int main()
{
    int n, b, t;
    cin >> n >> b >> t;
    int count = 0;
    for (int i = 0; i < n; i++)
    {
        int x;
        cin >> x;
        count += x;
    }
    cout << count << endl;
    int x;
    x = b - count;
    cout << x << endl;
    if (x < t)
        cout << "LOW";
    else
        cout << "ENOUGH";
    return 0;
}
