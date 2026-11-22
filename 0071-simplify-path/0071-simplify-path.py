class Solution:
    def simplifyPath(self, path: str) -> str:
        arr_path = path.split("/")
        stack = []  # lo stack dei precedenti

        for curr in arr_path:
            if curr == "":
                continue

            if stack and curr == "..":
                stack.pop()
            if curr != "." and curr != "..":
                stack.append(curr)
        
        return "/" + "/".join(stack)
