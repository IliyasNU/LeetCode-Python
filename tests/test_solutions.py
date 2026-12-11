"""Tests for every solution. Run from the repo root:  python -m pytest -q"""
import importlib
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from common import build_list, build_tree, list_to_array, tree_to_list  # noqa: E402
from nested_integer import nested_list  # noqa: E402


def mod(name):
    return importlib.import_module(name)


def S(name):
    return mod(name).Solution()


def test_140():
    s = S("LC140_WordBreakII")
    assert sorted(s.wordBreak("catsanddog", ["cat", "cats", "and", "sand", "dog"])) == ["cat sand dog", "cats and dog"]
    assert s.wordBreak("catsandog", ["cats", "dog", "sand", "and", "cat"]) == []


def test_156():
    root = build_tree([1, 2, 3, 4, 5])
    assert tree_to_list(S("LC156_BinaryTreeUpsideDown").upsideDownBinaryTree(root)) == [4, 5, 2, None, None, 3, 1]


def test_159_340():
    s = S("LC159_LongestSubstringTwoDistinctChars")
    assert s.lengthOfLongestSubstringTwoDistinct("eceba") == 3
    assert s.lengthOfLongestSubstringTwoDistinct("ccaabbb") == 5
    assert s.lengthOfLongestSubstringTwoDistinct("a") == 1
    k = S("LC340_LongestSubstringKDistinctChars")
    assert k.lengthOfLongestSubstringKDistinct("eceba", 2) == 3
    assert k.lengthOfLongestSubstringKDistinct("aa", 1) == 2
    assert k.lengthOfLongestSubstringKDistinct("abaccc", 2) == 4


def test_170():
    t = mod("LC170_TwoSumIII_Design").TwoSum()
    for x in (1, 3, 5):
        t.add(x)
    assert t.find(4) and not t.find(7) and not t.find(2)
    t.add(1)
    assert t.find(2)


def test_243_244_245():
    words = ["practice", "makes", "perfect", "coding", "makes"]
    assert S("LC243_ShortestWordDistance").shortestDistance(words, "coding", "practice") == 3
    assert S("LC243_ShortestWordDistance").shortestDistance(words, "makes", "coding") == 1
    wd = mod("LC244_ShortestWordDistanceII").WordDistance(words)
    assert wd.shortest("coding", "practice") == 3 and wd.shortest("makes", "coding") == 1
    s = S("LC245_ShortestWordDistanceIII")
    assert s.shortestWordDistance(words, "makes", "coding") == 1
    assert s.shortestWordDistance(words, "makes", "makes") == 3


def test_246_247():
    s = S("LC246_StrobogrammaticNumber")
    assert s.isStrobogrammatic("69") and s.isStrobogrammatic("88") and s.isStrobogrammatic("818")
    assert not s.isStrobogrammatic("962") and not s.isStrobogrammatic("6")
    s2 = S("LC247_StrobogrammaticNumberII")
    assert sorted(s2.findStrobogrammatic(2)) == ["11", "69", "88", "96"]
    assert sorted(s2.findStrobogrammatic(1)) == ["0", "1", "8"]
    assert len(s2.findStrobogrammatic(4)) == 20


def test_249():
    res = S("LC249_GroupShiftedStrings").groupStrings(["abc", "bcd", "acef", "xyz", "az", "ba", "a", "z"])
    assert sorted(sorted(g) for g in res) == sorted([["abc", "bcd", "xyz"], ["acef"], ["az", "ba"], ["a", "z"]])


def test_254():
    s = S("LC254_FactorCombinations")
    assert s.getFactors(1) == [] and s.getFactors(37) == []
    assert sorted(s.getFactors(12)) == [[2, 2, 3], [2, 6], [3, 4]]


def test_256_265():
    assert S("LC256_PaintHouse").minCost([[17, 2, 17], [16, 16, 5], [14, 3, 19]]) == 10
    s = S("LC265_PaintHouseII")
    assert s.minCostII([[1, 5, 3], [2, 9, 4]]) == 5
    assert s.minCostII([[1, 3], [2, 4]]) == 5
    assert s.minCostII([[7]]) == 7


def test_259():
    s = S("LC259_3SumSmaller")
    assert s.threeSumSmaller([-2, 0, 1, 3], 2) == 2
    assert s.threeSumSmallerHashMap([-2, 0, 1, 3], 2) == 2


def test_266():
    s = S("LC266_PalindromePermutation")
    assert s.canPermutePalindrome("carerac") and not s.canPermutePalindrome("code")


def test_270():
    assert S("LC270_ClosestBinarySearchTreeValue").closestValue(build_tree([4, 2, 5, 1, 3]), 3.714286) == 4


def test_276():
    s = S("LC276_PaintFence")
    for n, k, want in [(3, 2, 6), (1, 1, 1), (7, 2, 42), (3, 1, 0), (2, 1, 1)]:
        assert s.numWays(n, k) == want
        assert s.numWays1(n, k) == want


def test_280():
    s = S("LC280_WiggleSort")
    for fn in (s.wiggleSort, s.wiggleSort2):
        a = [3, 5, 2, 1, 6, 4]
        fn(a)
        assert all((a[i] <= a[i + 1]) if i % 2 == 0 else (a[i] >= a[i + 1]) for i in range(len(a) - 1))


def test_281():
    it = mod("LC281_ZigzagIterator").ZigzagIterator([1, 2], [3, 4, 5, 6])
    out = []
    while it.hasNext():
        out.append(it.next())
    assert out == [1, 3, 2, 4, 5, 6]


def test_288():
    v = mod("LC288_UniqueWordAbbreviation").ValidWordAbbr(["deer", "door", "cake", "card"])
    assert [v.isUnique(w) for w in ["dear", "cart", "cane", "make", "cake"]] == [False, True, False, True, True]


def test_293_294():
    assert sorted(S("LC293_FlipGame").generatePossibleNextMoves("++++")) == ["++--", "+--+", "--++"]
    s = S("LC294_FlipGameII")
    assert s.canWin("++++") and not s.canWin("+") and not s.canWin("+++++")


def test_320():
    res = S("LC320_GeneralizedAbbreviation").generateAbbreviations("word")
    assert len(res) == 16 and {"word", "4", "1o1d", "w3", "2r1"} <= set(res)


def test_339_364():
    assert S("LC339_NestedListWeightSum").depthSum(nested_list([[1, 1], 2, [1, 1]])) == 10
    assert S("LC339_NestedListWeightSum").depthSum(nested_list([1, [4, [6]]])) == 27
    assert S("LC364_NestedListWeightSumII").depthSumInverse(nested_list([[1, 1], 2, [1, 1]])) == 8
    assert S("LC364_NestedListWeightSumII").depthSumInverse(nested_list([1, [4, [6]]])) == 17


def test_348():
    t = mod("LC348_DesignTicTacToe").TicTacToe(3)
    moves = [(0, 0, 1), (0, 2, 2), (2, 2, 1), (1, 1, 2), (2, 0, 1), (1, 0, 2), (2, 1, 1)]
    assert [t.move(*m) for m in moves] == [0, 0, 0, 0, 0, 0, 1]


def test_356():
    s = S("LC356_LineReflection")
    assert s.isReflected([[1, 1], [-1, 1]]) and not s.isReflected([[1, 1], [-1, -1]])
    assert s.isReflected([[0, 0], [1, 0], [3, 0]]) is False
    assert s.isReflected([[1, 2], [2, 2], [1, 4], [2, 4]])


def test_359_362():
    lg = mod("LC359_LoggerRateLimiter").Logger()
    calls = [(1, "foo"), (2, "bar"), (3, "foo"), (8, "bar"), (10, "foo"), (11, "foo")]
    assert [lg.shouldPrintMessage(t, m) for t, m in calls] == [True, True, False, False, False, True]
    hc = mod("LC362_DesignHitCounter").HitCounter()
    for ts in (1, 2, 3):
        hc.hit(ts)
    assert hc.getHits(4) == 3
    hc.hit(300)
    assert hc.getHits(300) == 4 and hc.getHits(301) == 3


def test_360():
    s = S("LC360_SortTransformedArray")
    assert s.sortTransformedArray([-4, -2, 2, 4], 1, 3, 5) == [3, 9, 15, 33]
    assert s.sortTransformedArray([-4, -2, 2, 4], -1, 3, 5) == [-23, -5, 1, 7]
    assert s.sortTransformedArray([-4, -2, 2, 4], 0, -2, 1) == [-7, -3, 5, 9]


def test_361():
    grid = [list("0E00"), list("E0WE"), list("0E00")]
    assert S("LC361_BombEnemy").maxKilledEnemies(grid) == 3


def test_366():
    s = S("LC366_FindLeavesOfBinaryTree")
    assert s.findLeaves(build_tree([1, 2, 3, 4, 5])) == [[4, 5, 3], [2], [1]]
    assert s.findLeaves2(build_tree([1, 2, 3, 4, 5])) == [[4, 5, 3], [2], [1]]


def test_369_445():
    s = S("LC369_PlusOneLinkedList")
    assert list_to_array(s.plusOne(build_list([1, 2, 3]))) == [1, 2, 4]
    assert list_to_array(s.plusOne(build_list([9, 9]))) == [1, 0, 0]
    assert list_to_array(s.plusOne(build_list([1, 9]))) == [2, 0]
    a = S("LC445_AddTwoNumbersII")
    assert list_to_array(a.addTwoNumbers(build_list([7, 2, 4, 3]), build_list([5, 6, 4]))) == [7, 8, 0, 7]
    assert list_to_array(a.addTwoNumbers(build_list([5]), build_list([5]))) == [1, 0]


def test_370():
    assert S("LC370_RangeAddition").getModifiedArray(5, [[1, 3, 2], [2, 4, 3], [0, 2, -2]]) == [-2, 0, 3, 5, 3]


def test_408():
    s = S("LC408_ValidWordAbbreviation")
    assert s.validWordAbbreviation("internationalization", "i12iz4n")
    assert not s.validWordAbbreviation("apple", "a2e")
    assert not s.validWordAbbreviation("a", "01")
    assert s.validWordAbbreviation("word", "4")


def test_422_434_439():
    s = S("LC422_ValidWordSquare")
    assert s.validWordSquare(["abcd", "bnrt", "crmy", "dtye"]) and s.validWordSquare(["abcd", "bnrt", "crm", "dt"])
    assert not s.validWordSquare(["ball", "area", "read", "lady"])
    assert S("LC434_NumberOfSegments").countSegments("Hello, my name is John") == 5
    assert S("LC434_NumberOfSegments").countSegments("    ") == 0
    t = S("LC439_TernaryExpressionParser")
    assert t.parseTernary("T?2:3") == "2" and t.parseTernary("F?1:T?4:5") == "4" and t.parseTernary("T?T?F:5:3") == "F"


def test_442():
    assert sorted(S("LC442_FindAllDuplicates").findDuplicates([4, 3, 2, 7, 8, 2, 3, 1])) == [2, 3]


def test_449():
    c = mod("LC449_SerializeDeserializeBST").Codec()
    for vals in ([2, 1, 3], [], [5, 3, 6, 2, 4, None, 7], [10, None, 20, 15]):
        root = build_tree(vals)
        assert tree_to_list(c.deserialize(c.serialize(root))) == tree_to_list(root)


def test_450():
    s = S("LC450_DeleteNodeinBST")
    assert tree_to_list(s.deleteNode(build_tree([5, 3, 6, 2, 4, None, 7]), 3)) == [5, 4, 6, 2, None, None, 7]
    assert tree_to_list(s.deleteNode(build_tree([5, 3, 6, 2, 4, None, 7]), 0)) == [5, 3, 6, 2, 4, None, 7]
    assert tree_to_list(s.deleteNode(build_tree([5, 3, 8, None, None, 6, 9, None, 7]), 5)) == [6, 3, 8, None, None, 7, 9]
    assert s.deleteNode(build_tree([1]), 1) is None


def test_451():
    r = S("LC451_SortCharByFreq").frequencySort("tree")
    assert r in ("eert", "eetr")


def test_474():
    assert S("LC474_OnesAndZeros").findMaxForm(["10", "0001", "111001", "1", "0"], 5, 3) == 4
    assert S("LC474_OnesAndZeros").findMaxForm(["10", "0", "1"], 1, 1) == 2


def test_481():
    s = S("LC481_MagicalString")
    assert [s.magicalString(n) for n in (1, 3, 4, 6, 10)] == [1, 1, 2, 3, 5]


def test_484():
    s = S("LC484_FindPermutation")
    assert s.findPermutation("I") == [1, 2] and s.findPermutation("DI") == [2, 1, 3]
    assert s.findPermutation("IDDI") == [1, 4, 3, 2, 5]


def test_488():
    s = S("LC488_ZumaGame")
    assert s.findMinStep("WRRBBW", "RB") == -1
    assert s.findMinStep("WWRRBBWW", "WRBRW") == 2
    assert s.findMinStep("G", "GGGGG") == 2
    assert s.findMinStep("RBYYBBRRB", "YRBGB") == 3


def test_492_494():
    s = S("LC492_ConstructRectangle")
    assert s.constructRectangle(4) == [2, 2] and s.constructRectangle(37) == [37, 1] and s.constructRectangle(122122) == [427, 286]
    assert S("LC494_TargetSum").findTargetSumWays([1, 1, 1, 1, 1], 3) == 5
    assert S("LC494_TargetSum").findTargetSumWays([0, 0, 1], 1) == 4


def test_691():
    s = S("LC691_StickersToSpellWord")
    assert s.minStickers(["with", "example", "science"], "thehat") == 3
    assert s.minStickers(["notice", "possible"], "basicbasic") == -1
