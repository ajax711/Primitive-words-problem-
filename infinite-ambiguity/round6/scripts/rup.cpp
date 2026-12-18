// Replay the positive-hint fragment of text LRAT. No RAT steps accepted.
// Input is trusted DIMACS and the accompanying solver-generated proof.
#include <fstream>
#include <iostream>
#include <vector>
#include <stdexcept>
#include <string>
using namespace std;

void require(bool ok) {
    if (!ok) throw runtime_error("invalid input or failed unit propagation");
}
int main(int argc, char **argv) {
    require(argc==3);
    ifstream f(argv[1]), proof(argv[2]);
    string a,b;
    int n,m;
    require(bool(f>>a>>b>>n>>m) && a=="p" && b=="cnf" && n>0 && m>0);
    vector<vector<int>> clauses(1);
    auto readClause = [&](istream &in) {
        vector<int> row;
        int x;
        while (true) {
            require(bool(in>>x) && x>=-n && x<=n);
            if (!x) return row;
            row.push_back(x);
        }
    };
    for (int i=0;i<m;i++) clauses.push_back(readClause(f));
    require(!(f>>a));
    int id, hint;
    vector<int> values(n+1);
    vector<int> touched;
    while (proof>>id) {
        proof>>ws;
        if (proof.peek()=='d') {
            proof.get();
            do {
                require(bool(proof>>hint) && hint>=0 && hint<int(clauses.size()));
            } while (hint);
            continue;  // Keeping extra clauses is sound for RUP.
        }
        require(id==int(clauses.size()));
        auto conclusion = readClause(proof);
        auto assign = [&](int lit) {
            int &v = values.at(abs(lit));
            require(v!=-lit);
            touched.push_back(abs(lit));
            v=lit;
        };
        for (int x:conclusion) assign(-x);
        bool conflict=false;
        while (true) {
            require(bool(proof>>hint));
            if (!hint) break;
            require(!conflict && hint>0 && hint<id);
            int unit=0;
            for (int x:clauses[hint]) {
                int v=values[abs(x)];
                if (v==-x) continue;
                require(v==0 && (!unit || unit==x));
                unit=x;
            }
            if (unit) assign(unit);
            else conflict=true;
        }
        require(conflict);
        if (conclusion.empty()) {
            cout<<"verified empty clause "<<id<<" after "<<id-m<<" additions\n";
            return 0;
        }
        clauses.push_back(move(conclusion));
        for (int j:touched) values[j]=0;
        touched.clear();
    }
    throw runtime_error("no empty clause");
}
