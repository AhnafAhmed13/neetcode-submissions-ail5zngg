import heapq
class FileSharing:
    def __init__(self, m: int):
        self.chunk_users = {} # chunk : set(users)
        self.user_chunks = {} # user : set(chunks)
        self.next_user_id = 1
        self.reusable_ids = []

    def join(self, ownedChunks: List[int]) -> int:
        if self.reusable_ids:
            user_id = heapq.heappop(self.reusable_ids)
        else:
            user_id = self.next_user_id
            self.next_user_id += 1
        for chunk in ownedChunks:
            if chunk not in self.chunk_users:
                self.chunk_users[chunk] = set()
            self.chunk_users[chunk].add(user_id)
        self.user_chunks[user_id] = set(ownedChunks)
        return user_id
        
    def leave(self, userID: int) -> None:
        if userID in self.user_chunks:
            owned_chunks = self.user_chunks[userID]
            for chunk in owned_chunks:
                if chunk in self.chunk_users:
                    self.chunk_users[chunk].discard(userID)
            del self.user_chunks[userID]
            heapq.heappush(self.reusable_ids, userID)
                    
    def request(self, userID: int, chunkID: int) -> List[int]:
        if chunkID in self.chunk_users:
            res = sorted(list(self.chunk_users[chunkID]))
            if not res: return []
            self.chunk_users[chunkID].add(userID)
            self.user_chunks[userID].add(chunkID)
            return res
        return []