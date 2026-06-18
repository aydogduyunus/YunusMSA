import numpy as np

class DynamicProgrammingMSA:
    def __init__(self, match_score=1, mismatch_penalty=-1, gap_penalty=-2):
        # Skorlama kuralları
        self.match = match_score
        self.mismatch = mismatch_penalty
        self.gap = gap_penalty

    def pairwise_align(self, seq1, seq2):
        """Needleman-Wunsch algoritması ile iki diziyi hizalar (Dinamik Programlama)."""
        n, m = len(seq1), len(seq2)
        
        # Skor matrisini sıfırlarla oluştur
        score_matrix = np.zeros((n + 1, m + 1))
        
        # Matrisin ilk satırını ve sütununu boşluk (gap) cezaları ile doldur
        for i in range(n + 1):
            score_matrix[i][0] = self.gap * i
        for j in range(m + 1):
            score_matrix[0][j] = self.gap * j
            
        # Skor matrisinin içini doldur
        for i in range(1, n + 1):
            for j in range(1, m + 1):
                # Karakterler eşleşiyor mu yoksa eşleşmiyor mu kontrolü
                if seq1[i - 1] == seq2[j - 1]:
                    score = self.match
                else:
                    score = self.mismatch
                    
                match_score = score_matrix[i - 1][j - 1] + score
                delete_score = score_matrix[i - 1][j] + self.gap
                insert_score = score_matrix[i][j - 1] + self.gap
                
                # O hücre için en yüksek skoru seç
                score_matrix[i][j] = max(match_score, delete_score, insert_score)
                
        # Geriye doğru iz sürme (Traceback) - Matristen hizalanmış diziyi çıkartma
        align1, align2 = "", ""
        i, j = n, m
        while i > 0 and j > 0:
            current = score_matrix[i][j]
            diagonal = score_matrix[i - 1][j - 1]
            left = score_matrix[i - 1][j]
            
            score = self.match if seq1[i - 1] == seq2[j - 1] else self.mismatch
            
            if current == diagonal + score:
                align1 += seq1[i - 1]
                align2 += seq2[j - 1]
                i -= 1
                j -= 1
            elif current == left + self.gap:
                align1 += seq1[i - 1]
                align2 += "-"
                i -= 1
            else:
                align1 += "-"
                align2 += seq2[j - 1]
                j -= 1
                
        # Kalan karakterleri ekle
        while i > 0:
            align1 += seq1[i - 1]
            align2 += "-"
            i -= 1
        while j > 0:
            align1 += "-"
            align2 += seq2[j - 1]
            j -= 1
            
        # Sondan başa doğru okuduğumuz için stringleri ters çeviriyoruz
        return align1[::-1], align2[::-1]

    def align(self, sequences):
        """Birden fazla diziyi (MSA) kademeli olarak hizalar."""
        if not sequences:
            return []
        if len(sequences) == 1:
            return sequences
            
        # İlk diziyi temel alarak başla
        aligned_seqs = [sequences[0]]
        
        # Diğer tüm dizileri dinamik programlama ile ilk diziye göre hizala
        for i in range(1, len(sequences)):
            base_seq = aligned_seqs[0].replace("-", "")
            new_seq = sequences[i]
            
            a1, a2 = self.pairwise_align(base_seq, new_seq)
            
            aligned_seqs[0] = a1
            aligned_seqs.append(a2)
            
        # Tüm dizileri ekranda düzgün hizalanmış gösterebilmek için aynı uzunluğa getir
        max_len = max(len(s) for s in aligned_seqs)
        for i in range(len(aligned_seqs)):
            aligned_seqs[i] = aligned_seqs[i].ljust(max_len, '-')
            
        return aligned_seqs