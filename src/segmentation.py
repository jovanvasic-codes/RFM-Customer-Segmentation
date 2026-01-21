import pandas as pd

def assign_segment(row):
    r, f, m = row['R_Score'], row['F_Score'], row['M_Score']
    
    # Champions: R(4-5), F(4-5), M(4-5)
    if r >= 4 and f >= 4 and m >= 4:
        return 'Champions'
    # Loyal Customers: R(2-4), F(3-4), M(4-5)
    if (2 <= r <= 4) and (3 <= f <= 4) and (m >= 4):
        return 'Loyal Customers'
    # Potential Loyalists: R(3-5), F(1-3), M(1-3)
    if (r >= 3) and (f <= 3) and (m <= 3):
        return 'Potential Loyalists'
    # New Customers: R(4-5), F(<2), M(<2)
    if r >= 4 and f < 2 and m < 2:
        return 'New Customers'
    # Promising: R(3-4), F(<2), M(<2)
    if (3 <= r <= 4) and f < 2 and m < 2:
        return 'Promising'
    # Need Attention: R(3-4), F(3-4), M(3-4)
    if (3 <= r <= 4) and (3 <= f <= 4) and (3 <= m <= 4):
        return 'Need Attention'
    # About to Sleep: R(2-3), F(<3), M(<3)
    if (2 <= r <= 3) and f < 3 and m < 3:
        return 'About to Sleep'
    # At Risk: R(<3), F(2-5), M(2-5)
    if r < 3 and (2 <= f <= 5) and (2 <= m <= 5):
        return 'At Risk'
    # Can't Lose Them: R(<2), F(4-5), M(4-5)
    if r < 2 and f >= 4 and m >= 4:
        return 'Can\'t Lose Them'
    # Hibernating: R(2-3), F(2-3), M(2-3)
    if (2 <= r <= 3) and (2 <= f <= 3) and (2 <= m <= 3):
        return 'Hibernating'
    # Lost: R(<2), F(<2), M(<2)
    if r < 2 and f < 2 and m < 2:
        return 'Lost'
    
    return 'Other'