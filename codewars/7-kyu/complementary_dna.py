import codewars_test as test

def DNA_strand(dna):
    new_dna = dna.replace('A','1').replace('T','2').replace('C','3').replace('G','4')
    new_dna = new_dna.replace('1','T').replace('2', 'A').replace('3', 'G').replace('4','C')
    return new_dna


@test.describe("Fixed Tests")
def fixed_tests():
    @test.it('Basic Test Cases')
    def basic_test_cases():     
        test.assert_equals(DNA_strand("AAAA"),"TTTT","String AAAA is")
        test.assert_equals(DNA_strand("ATTGC"),"TAACG","String ATTGC is")
        test.assert_equals(DNA_strand("GTAT"),"CATA","String GTAT is")