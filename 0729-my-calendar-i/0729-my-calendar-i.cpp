class MyCalendar {
private:
    set<pair<int, int>> intervals;
public:
    MyCalendar() {}
    
    bool book(int startTime, int endTime)
    {
        // returna iteratore right che punta all'elemento >= {startTime,endTime}. per accedere usare -> 
        auto right = intervals.lower_bound({startTime, endTime}); // oppure {startTime,startTime}

        if (right != intervals.end() && endTime > right->first) 
            return false;
        
        if (right != intervals.begin())
        {
            auto left = --right;
            if (startTime < left->second)
                return false;
        }

        intervals.insert({startTime, endTime});
        return true;
    }
};

/**
 * Your MyCalendar object will be instantiated and called as such:
 * MyCalendar* obj = new MyCalendar();
 * bool param_1 = obj->book(startTime,endTime);
 */