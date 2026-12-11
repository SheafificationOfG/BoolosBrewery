# Hard mode depth-6 optimized strategy
# Verified exact average: 9/2 = 4.500000000000 questions (1944/432 cases)
# Max depth: 6, engg_question_limit: 1
# Depth distribution (out of 432): {3: 4, 4: 228, 5: 180, 6: 20}
from base64 import b85decode
from functools import reduce
from itertools import permutations, product
from json import loads
from zlib import decompress
from strats import *

_RESPONSES = (Foo, Bar, Baz)
_FIELDS = (Math, Phys, Phil, Engg)
_PERSONAS = (Alice, Bob, Charlie, Dan)
_ROLES = list(permutations(_FIELDS))
_SCENARIOS = list(product(permutations(_RESPONSES), _ROLES))
_TREE = loads(decompress(b85decode("c-oCuTXN(!47|&H`-1>M3f!xt@-gL2E|JRJg9bo}df2gQYp9(e@#=1X{^v!nUw`n&OS%ZjD21pDvX4@_v{GbiQslRNLGt?Z<5g{Y{djRvW>sucdsW-W%=TH{_F2fjP;4Kzoy<C8UpzPz@8X}>kFC6gX^J1;`L$Yr)NEy2?Ps+JsM~h6?FEs*grAun*2hiA>({WQ#YydPQn@@odK~3uZjf)YOg3A4F(bB)C>tH8<g%vkEh{j8rRNyABTvDLC5rsIC5k9505(rLB6=zreOGrDNzhS+u~@CS`N?b6-cdqQwr!9XYFGpoNu@lzR_1OfaIRjaAwSI4(L}a@)6o>qb^s$YP&vq;r&!mgPFus^B!gybS(p=u>rwYS=zq{p*s9~LTT8q-crcQF!(cI15=FwSZwJ0lBSdnJSp$%o`-3O6|1icuXMD-Gk|94Z5S~4v;b55wBS^tZGN>j9`c>(6mclL-K%sc4*P4G`VyMM@as@R?sIsB}>_RZF4CLC(P*y$BJ(lp^Le^9Oqvx}I&)HKzOmVz&sHSqLMzWfUAl_OXk+%cn5V?40ICqI>PupozPqlknr*nC^%RZ~5OMX26t*PlE2G+7x;W3w4L2iz0<sJq|zHd~!5;lz*j%@@dhL#ELSdu)>hT|<!MNb6;jxHj}mdyO*RIeEj$N((8qIUlMC3w0fj*@Ozw<J~7Bn8#bcGZ(Q*4Cn{e>t^)JLTP-a7egHjkZ@sGVbP$kEn;Z>j5A;2U4)p?;Z}j;c?Orm;L3!dD?En<IIG{Q%f}in!t=(TRfik#mKB?j<AXmhN?;qh1GrZn|s$GE{+Yk(6DkG9_0t>?9sAnS5HIcUE|nBH&H0QknnBUgS!xh*GsO$b|LYGnqf`QsQgSc<VE$)<H>p}^>kelo1}m^xgjS_o>(yQKcHq$^TM;(en7sRIt0aI#zT?rRBt1A9cC3%6FkAy2FYuG7G5L@B9ITQoeGy?wa1`F%oW0If`9{V2B?!PlZKXy&uQSe4a{>?0rStx=|gH~GG9QEk_r$EC3ezEpp@f9*;<;H|L^qo$zENPon=q%wOxAN=Z-%%zTGigyUV%xJT^}gJacI)D3^OgM4z`9DbYv-GmSj|9(mDht@>~!JJ~`{MGF+~g)sIs74&K%BGvu2aZ*_rmaHu02o|(Gr+=M_kQ^V9(Mrb0kA4@tCFe4M|9(Gks(B07ZyN`PYK9YAK)Hc6Crh8DkCc`R%3rj{H4)Wi8qn+;5uV(e1V8o)Hw5+q0%xzwMp6l24Fn5NP^WRy>xn!;NmLRg_TcJiqFsG+I7h5bCinvWk{4crH?XReb?otykt~p47ea2?$s0e9s}Mtvy3ZjZIYel?H>6Y)A9B#RDm6O)HBh*G0e%EnGcd`1)7m%FZUxT0Nsnuj^zNZb&)7ZDW8BJDQX?eosJ1EB_G6T`iPDxRZHW@H+W!3ydq(xP")).decode("ascii"))


class Strategy(Hard):
    engg_question_limit = 1

    def solve(self):
        nid = 1
        while True:
            entry = _TREE[str(nid)]
            if isinstance(entry, int):
                for person, field in zip(_PERSONAS, _ROLES[entry]):
                    self.guess[person] = field
                return
            p_idx, mask_hex = entry
            mask = int(mask_hex, 16)
            clauses = []
            for sc_idx, (w_perm, f_perm) in enumerate(_SCENARIOS):
                if (mask >> sc_idx) & 1:
                    # Only queries Mathematician, Physicist, Philosopher (never Engineer!)
                    c = reduce(
                        Expr.and_,
                        [p.studies(f) for p, f in zip(_PERSONAS, f_perm)]
                        + [
                            Mathematician.ask(True).equals(w_perm[0]),
                            Physicist.ask(True).equals(w_perm[1]),
                            Philosopher.ask(True).equals(w_perm[2]),
                        ],
                    )
                    clauses.append(c)
            expr = reduce(Expr.or_, clauses) if clauses else Expr(False)
            resp = self.get_response(_PERSONAS[p_idx].ask(expr))
            nid = nid * 3 + _RESPONSES.index(resp)
