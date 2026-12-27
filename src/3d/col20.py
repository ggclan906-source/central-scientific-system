# ================================================================ столкновения воздуховодов: каждый прямой короб и круглая труба получают препятствие
nc_=0; have_=np.array(COLS)
for g_,m_,s_,k_,P_ in PRIM:
    if s_ or m_ not in('galv','alu') : continue
    p_=np.asarray(P_); lo_,hi_=p_.min(0),p_.max(0); d_=hi_-lo_; q_=np.sort(d_)
    if q_[2]<.45 or q_[0]<.20 or q_[1]<.24: continue
    if len(p_)==8:
        if np.abs(np.minimum(np.abs(p_-lo_),np.abs(p_-hi_))).max()>.01: continue                    # повёрнутые не трогаю
    elif not (abs(q_[0]-q_[1])<.02 or abs(q_[1]-q_[2])<.02 or (np.abs(p_-lo_)<.05).any(0).all()): continue
    if len(have_) and ((have_[:,:3]<=lo_+.05)&(have_[:,3:6]>=hi_-.05)).all(1).any(): continue
    COLS.append([float(v) for v in (*lo_,*hi_)]); nc_+=1
print('препятствий у воздуховодов добавлено',nc_)
