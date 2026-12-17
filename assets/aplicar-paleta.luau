--[[
    MINA INFINITA - Aplicar paleta nos assets importados
    PC 1 (arte) mantem este arquivo. PC 2 pode rodar sempre que importar um FBX.

    POR QUE ISSO EXISTE
    O importador de FBX do Roblox NAO traz as cores definidas no Blender: toda
    MeshPart chega branca. Por isso cada asset e exportado com uma MeshPart por
    cor, e a cor de verdade e aplicada aqui, por nome de peca.

    COMO USAR
    1. Importe o FBX no Studio (File > Importar, "Rescale if too large" DESMARCADO)
    2. Cole este script na barra de comandos do Studio e execute
    3. As pecas ganham cor, material e solda

    Mudar a cor de um minerio e mudar uma linha aqui, sem reexportar nada.
]]

local PALETA = {
    -- picaretas
    Pickaxe_Madeira_01_Cabo    = {Color3.fromRGB(124,  82,  46), Enum.Material.Wood,          0.00},
    Pickaxe_Madeira_01_Cabeca  = {Color3.fromRGB(150, 154, 158), Enum.Material.SmoothPlastic, 0.04},

    -- minerios do bioma 1 (Entrada de Pedra)
    Ore_Cobre_01_Rocha         = {Color3.fromRGB( 84,  77,  71), Enum.Material.Slate,         0.00},
    Ore_Cobre_01_Veios         = {Color3.fromRGB(199,  94,  36), Enum.Material.SmoothPlastic, 0.08},

    -- minerios do bioma 2 (Cavernas de Cristal)
    Ore_CristalAzul_01_Rocha   = {Color3.fromRGB( 51,  59,  82), Enum.Material.Slate,         0.00},
    Ore_CristalAzul_01_Veios   = {Color3.fromRGB( 66, 184, 245), Enum.Material.Neon,          0.00},
}

-- Peca que vira PrimaryPart de cada modelo, por trecho do nome
local PRINCIPAL = {"_Cabo", "_Rocha"}

local function colorir(parte)
    for chave, def in pairs(PALETA) do
        if parte.Name:find(chave, 1, true) then
            parte.Color       = def[1]
            parte.Material    = def[2]
            parte.Reflectance = def[3]
            return true
        end
    end
    return false
end

local function montar(modelo)
    local partes = {}
    for _, d in ipairs(modelo:GetDescendants()) do
        if d:IsA("BasePart") then table.insert(partes, d) end
    end
    if #partes == 0 then return 0, false end

    local principal = partes[1]
    for _, p in ipairs(partes) do
        for _, chave in ipairs(PRINCIPAL) do
            if p.Name:find(chave, 1, true) then principal = p end
        end
    end
    modelo.PrimaryPart = principal

    local coloridas = 0
    for _, p in ipairs(partes) do
        if colorir(p) then coloridas = coloridas + 1 end
        p.CanCollide = (p == principal)
        if p ~= principal then
            for _, w in ipairs(p:GetChildren()) do
                if w:IsA("WeldConstraint") then w:Destroy() end
            end
            local w = Instance.new("WeldConstraint")
            w.Part0, w.Part1, w.Parent = principal, p, principal
        end
    end
    principal.Anchored = true
    return coloridas, true
end

local total, modelos = 0, 0
for _, obj in ipairs(workspace:GetDescendants()) do
    if obj:IsA("Model") and obj.PrimaryPart == nil then
        local temMesh = false
        for _, d in ipairs(obj:GetDescendants()) do
            if d:IsA("MeshPart") then temMesh = true break end
        end
        if temMesh then
            local n, ok = montar(obj)
            if ok then total, modelos = total + n, modelos + 1 end
        end
    end
end

print(string.format("[MINA INFINITA] %d modelo(s) montado(s), %d peca(s) colorida(s)", modelos, total))
