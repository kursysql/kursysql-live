

SELECT
    COALESCE(parent.Name, category.Name, N'(bez kategorii)') AS CategoryName,
    COUNT(*) AS OrderLineCount,
    CAST(SUM(d.LineTotal) AS decimal(19, 2)) AS SalesAmount
FROM SalesLT.SalesOrderDetail AS d
INNER JOIN SalesLT.SalesOrderHeader AS h
    ON h.SalesOrderID = d.SalesOrderID
INNER JOIN SalesLT.Product AS p
    ON p.ProductID = d.ProductID
LEFT JOIN SalesLT.ProductCategory AS category
    ON category.ProductCategoryID = p.ProductCategoryID
LEFT JOIN SalesLT.ProductCategory AS parent
    ON parent.ProductCategoryID = category.ParentProductCategoryID
WHERE h.Status = 5
GROUP BY COALESCE(parent.Name, category.Name, N'(bez kategorii)')
ORDER BY SalesAmount DESC, CategoryName;



