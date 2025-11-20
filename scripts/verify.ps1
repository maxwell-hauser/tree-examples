# PowerShell verification script for tree-examples package
# Tests package installation and functionality without virtual environment

Write-Host "`n========================================" -ForegroundColor Cyan
Write-Host "  Tree Examples - Verification Script" -ForegroundColor Cyan
Write-Host "========================================`n" -ForegroundColor Cyan

# Test 1: Check Python version
Write-Host "[1/6] Checking Python version..." -ForegroundColor Yellow
$pythonVersion = python --version 2>&1
Write-Host "      $pythonVersion" -ForegroundColor Green

# Test 2: Import package
Write-Host "`n[2/6] Testing package import..." -ForegroundColor Yellow
$importTest = python -c "from tree_examples import BinaryTree, BinarySearchTree; print('✓ Package imported successfully')" 2>&1
if ($LASTEXITCODE -eq 0) {
    Write-Host "      $importTest" -ForegroundColor Green
} else {
    Write-Host "      ✗ Import failed: $importTest" -ForegroundColor Red
    exit 1
}

# Test 3: Test BinaryTree
Write-Host "`n[3/6] Testing BinaryTree..." -ForegroundColor Yellow
$treeCode = "from tree_examples import BinaryTree, inorder_list; tree = BinaryTree('A'); tree.insert_left('B'); tree.insert_right('C'); result = inorder_list(tree); assert result == ['B', 'A', 'C']; print('✓ BinaryTree working correctly')"
$treeTest = python -c $treeCode 2>&1
if ($LASTEXITCODE -eq 0) {
    Write-Host "      $treeTest" -ForegroundColor Green
} else {
    Write-Host "      ✗ BinaryTree test failed: $treeTest" -ForegroundColor Red
    exit 1
}

# Test 4: Test BinarySearchTree
Write-Host "`n[4/6] Testing BinarySearchTree..." -ForegroundColor Yellow
$bstCode = "from tree_examples import BinarySearchTree; bst = BinarySearchTree(); [bst.insert(v) for v in [5,3,7,1,4,6,9]]; assert len(bst)==7; assert bst.search(4); assert not bst.search(10); assert bst.get_min()==1; assert bst.get_max()==9; bst.delete(3); assert len(bst)==6; print('✓ BinarySearchTree working correctly')"
$bstTest = python -c $bstCode 2>&1
if ($LASTEXITCODE -eq 0) {
    Write-Host "      $bstTest" -ForegroundColor Green
} else {
    Write-Host "      ✗ BST test failed: $bstTest" -ForegroundColor Red
    exit 1
}

# Test 5: Test binary search
Write-Host "`n[5/6] Testing binary search..." -ForegroundColor Yellow
$searchCode = "from tree_examples import binary_search, binary_search_recursive; arr=[1,3,5,7,9]; assert binary_search(arr,5)==2; assert binary_search(arr,4) is None; assert binary_search_recursive(arr,7)==3; print('✓ Binary search working correctly')"
$searchTest = python -c $searchCode 2>&1
if ($LASTEXITCODE -eq 0) {
    Write-Host "      $searchTest" -ForegroundColor Green
} else {
    Write-Host "      ✗ Binary search test failed: $searchTest" -ForegroundColor Red
    exit 1
}

# Test 6: Run pytest
Write-Host "`n[6/6] Running full test suite..." -ForegroundColor Yellow
$testOutput = pytest tests/ -v 2>&1 | Out-String
if ($LASTEXITCODE -eq 0) {
    # Extract summary line
    $summary = ($testOutput -split "`n" | Select-String "passed").ToString().Trim()
    Write-Host "      ✓ $summary" -ForegroundColor Green
} else {
    Write-Host "      ✗ Some tests failed" -ForegroundColor Red
    Write-Host $testOutput
    exit 1
}

# Success message
Write-Host "`n========================================" -ForegroundColor Cyan
Write-Host "  ✓ All verifications passed!" -ForegroundColor Green
Write-Host "========================================`n" -ForegroundColor Cyan

Write-Host "Package is ready for use. Try:" -ForegroundColor White
Write-Host "  python -c 'from tree_examples import BinaryTree, BinarySearchTree'" -ForegroundColor Gray
Write-Host "  tree-demo" -ForegroundColor Gray
Write-Host ""
