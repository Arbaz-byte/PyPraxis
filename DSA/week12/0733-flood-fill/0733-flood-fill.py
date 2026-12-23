class Solution:
    def floodFill(self, image: list[list[int]], sr: int, sc: int, color: int) -> list[list[int]]:

        m,n = len(image), len(image[0])
        target_color = image[sr][sc]
        if target_color == color: 
            return image
        
        curr = [[sr, sc]]
        image[sr][sc] = color

        while curr:
            new_layer = []
            for r, c in curr:
                check = [(r+1, c), (r-1,c), (r, c+1), (r, c-1)]
                for cr, cc in check:
                    if cr >=0 and cc >= 0 and cr < m and cc < n and image[cr][cc] == target_color:
                        new_layer.append((cr, cc))
                        image[cr][cc] = color
            curr = new_layer
        
        return image
        