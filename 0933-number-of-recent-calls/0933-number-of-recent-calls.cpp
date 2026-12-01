class RecentCounter {
private:
    queue<int> q;
public:
    RecentCounter() {}
    
    int ping(int t) {
        q.push(t);

        // non puo mai succedere q.empty() perche ultimo valore sempre >
        while (q.front() < t - 3000)
            q.pop();

        return ssize(q);
    }
};

/**
 * Your RecentCounter object will be instantiated and called as such:
 * RecentCounter* obj = new RecentCounter();
 * int param_1 = obj->ping(t);
 */