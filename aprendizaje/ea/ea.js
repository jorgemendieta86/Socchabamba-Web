const areaFilter = document.querySelector('#ea-area');
const gradeFilter = document.querySelector('#ea-grado');
const competenceFilters = document.querySelector('#ea-competencias');
const summary = document.querySelector('#ea-resumen');
const status = document.querySelector('#ea-estado');
const results = document.querySelector('#ea-resultados');

const labels = { prevista: 'Prevista', borrador: 'En borrador', lista: 'Lista' };
const formats = { docx: 'Word editable', pdf: 'PDF' };
const audiences = { estudiante: 'Estudiantes', docente: 'Docentes · guía con rúbrica' };
const recipients = { ...audiences, ambos: 'Estudiantes y docentes' };

function element(tag, content, className) {
    const node = document.createElement(tag);
    if (content) node.textContent = content;
    if (className) node.className = className;
    return node;
}

function loadActivities(catalog) {
    return catalog.areas.flatMap(area => area.competencias.flatMap(competence =>
        Object.entries(competence.grados).flatMap(([grade, level]) =>
            Object.entries(level.actividades).map(([slot, title]) => {
                const id = `${area.id}-${competence.id}-${grade}-${slot}`;
                const activity = {
                    id, title, grade, areaId: area.id, competenceId: competence.id,
                    state: 'prevista', ...catalog.fichas[id]
                };
                if (activity.state === 'lista' && !readyToDownload(activity)) activity.state = 'borrador';
                return activity;
            })
        )
    ));
}

function countLabel(activities) {
    const counts = { lista: 0, borrador: 0, prevista: 0 };
    activities.forEach(activity => { counts[activity.state] += 1; });
    const plural = (count, singular, multiple) => `${count} ${count === 1 ? singular : multiple}`;
    return [
        plural(counts.lista, 'lista', 'listas'),
        `${counts.borrador} en borrador`,
        plural(counts.prevista, 'prevista', 'previstas')
    ].join(' · ');
}

function countStates(activities) {
    const counts = { lista: 0, borrador: 0, prevista: 0 };
    activities.forEach(activity => { counts[activity.state] += 1; });
    return counts;
}

function readyToDownload(activity) {
    return activity.state === 'lista' && Object.keys(audiences).every(audience =>
        Object.keys(formats).every(format => activity.archivos?.[audience]?.[format] ===
            `materiales/${activity.id}/${audience}.${format}`)
    );
}

function addDownloads(card, activity) {
    const resources = element('ul', '', 'ea-resource-list');
    for (const [audience, audienceLabel] of Object.entries(audiences)) {
        const row = element('li');
        row.append(element('strong', `${audienceLabel} `));
        for (const [format, formatLabel] of Object.entries(formats)) {
            const openLocalPdf = location.protocol === 'file:' && format === 'pdf';
            const linkLabel = openLocalPdf ? 'Abrir PDF' : formatLabel;
            const link = element('a', linkLabel);
            link.href = activity.archivos[audience][format];
            if (openLocalPdf) {
                link.target = '_blank';
                link.rel = 'noopener';
            } else {
                link.download = `${activity.id}-${audience}.${format}`;
            }
            link.setAttribute('aria-label', `${activity.title} · ${audienceLabel} · ${linkLabel}`);
            row.append(link, ' ');
        }
        resources.append(row);
    }
    card.append(resources);
}

function addExternalResources(card, activity, area, competence) {
    const valid = (activity.externos ?? []).filter(resource =>
        resource.titulo && resource.autor && resource.tipo && resource.anioOriginal &&
        /^\d{4}-\d{2}-\d{2}$/.test(resource.verificadoEl) &&
        Object.hasOwn(recipients, resource.destinatario) && /^https:\/\//i.test(resource.url)
    );
    if (!valid.length) return;
    card.append(element('h4', 'Enlaces de interés', 'ea-links-title'));
    for (const resource of valid) {
        const link = element('a', resource.titulo);
        link.href = resource.url;
        link.target = '_blank';
        link.rel = 'noopener';
        const row = element('p');
        row.append(link, ` · ${resource.tipo} · ${resource.autor} · ${resource.anioOriginal}`);
        card.append(row, element('p',
            `I.E. José Carlos Mariátegui · ${area.nombre} · ${activity.grade}.º de secundaria · ` +
            `${competence.nombre} · ${recipients[resource.destinatario]} · Actividad 2027 · ` +
            `Enlace verificado el ${resource.verificadoEl.split('-').reverse().join('/')}`,
            'ea-note'
        ));
    }
}

function addActivityImage(card, activity) {
    const image = activity.imagen;
    if (!image?.svg) return;
    const figure = element('figure', '', 'ea-activity-figure');
    const img = document.createElement('img');
    img.src = image.svg;
    img.alt = image.alt || `Ilustración de la actividad ${activity.title}`;
    img.width = 1200;
    img.height = 675;
    img.loading = 'lazy';
    img.decoding = 'async';
    figure.append(img);
    card.append(figure);
}

function renderActivity(activity, area, competence) {
    const card = element('article', '', 'ea-activity');
    card.id = activity.id;
    const heading = element('div', '', 'ea-activity-heading');
    heading.append(element('h3', activity.title),
        element('span', labels[activity.state], `ea-status ea-status-${activity.state}`));
    card.append(heading);
    addActivityImage(card, activity);
    if (activity.tarea) card.append(element('p', activity.tarea));
    if (activity.evidencia) card.append(element('p', `Evidencia · ${activity.evidencia}`, 'ea-note'));
    if (activity.apoyo) card.append(element('p', `Apoyo · ${activity.apoyo}`, 'ea-note'));
    if (readyToDownload(activity)) {
        addDownloads(card, activity);
        addExternalResources(card, activity, area, competence);
    } else {
        card.append(element('p', 'Esta actividad aún no tiene archivos descargables.', 'ea-note'));
    }
    return card;
}

function selectionUrl(area, grade, competence) {
    const url = new URL(location.href);
    for (const [key, value] of [['area', area], ['grado', grade], ['competencia', competence]]) {
        if (value) url.searchParams.set(key, value);
        else url.searchParams.delete(key);
    }
    return url;
}

function badgeClass(listas, total) {
    if (total > 0 && listas === total) return 'ea-badge-completa';
    if (listas > 0) return 'ea-badge-parcial';
    return 'ea-badge-vacia';
}

function competenceOverview(areaActivities, area, grade) {
    const panel = element('aside', '', 'ea-available');
    panel.setAttribute('aria-label', `Competencias de ${grade}.º de secundaria`);
    panel.append(element('p', `${area.nombre} · ${grade}.º de secundaria · competencia y avance`));
    const list = element('ul', '', 'ea-competence-list');
    let conListas = 0;
    for (const competence of area.competencias) {
        const activities = areaActivities.filter(activity =>
            activity.grade === grade && activity.competenceId === competence.id);
        const listas = activities.filter(activity => activity.state === 'lista').length;
        if (listas > 0) conListas += 1;
        const row = element('li', '', 'ea-competence-row');
        const link = element('a', competence.nombre);
        link.href = selectionUrl(area.id, grade, competence.id);
        const badge = element('span', `${listas}/${activities.length}`, `ea-badge ${badgeClass(listas, activities.length)}`);
        row.append(link, badge);
        if (listas === 0) row.append(element('span', 'Sin materiales', 'ea-badge ea-badge-vacia'));
        list.append(row);
    }
    panel.append(list);
    if (!conListas) {
        panel.append(element('p',
            'Esta área y grado aún no tienen materiales descargables. Elige otra área o grado.', 'ea-note'));
    }
    return panel;
}

function renderGlobalCoverage(catalog, activities) {
    const panel = element('aside', '', 'ea-coverage');
    panel.setAttribute('aria-label', 'Cobertura de materiales por área');
    panel.append(element('h2', 'Cobertura de materiales'));
    const totals = countStates(activities);
    const percentage = Math.round((totals.lista / activities.length) * 100);
    panel.append(element('p',
        `${totals.lista} de ${activities.length} actividades tienen materiales descargables (${percentage} %).`));
    const list = element('ul', '', 'ea-coverage-list');
    for (const area of catalog.areas) {
        const areaActivities = activities.filter(activity => activity.areaId === area.id);
        const areaTotals = countStates(areaActivities);
        const row = element('li');
        const head = element('div', '', 'ea-coverage-head');
        head.append(element('span', area.nombre),
            element('span', `${areaTotals.lista}/${areaActivities.length}`));
        const bar = element('div', '', 'ea-progress');
        const fill = element('span', '', 'ea-progress-fill');
        fill.style.width = `${(areaTotals.lista / areaActivities.length) * 100}%`;
        bar.append(fill);
        row.append(head, bar);
        list.append(row);
    }
    panel.append(list);
    return panel;
}

function init(catalog) {
    const activities = loadActivities(catalog);
    const competenceCount = catalog.areas.reduce((total, area) => total + area.competencias.length, 0);
    const byArea = new Map(catalog.areas.map(area => [area.id, area]));
    const selects = new Map();
    const chooseCompetence = 'Selecciona una competencia';

    for (const area of catalog.areas) {
        areaFilter.add(new Option(area.nombre, area.id));
        const field = element('label', 'Competencia');
        const select = element('select');
        select.id = `ea-comp-${area.id}`;
        field.htmlFor = select.id;
        select.add(new Option(chooseCompetence, ''));
        for (const competence of area.competencias) {
            const listas = activities.filter(activity => activity.areaId === area.id &&
                activity.competenceId === competence.id && activity.state === 'lista').length;
            select.add(new Option(`${competence.nombre} (${listas}/25)`, competence.id));
        }
        field.append(select);
        selects.set(area.id, select);
        competenceFilters.append(field);
        select.addEventListener('change', () => update(true));
    }

    function update(writeUrl) {
        const area = byArea.get(areaFilter.value);
        gradeFilter.disabled = !area;
        for (const [id, select] of selects) {
            select.parentElement.hidden = id !== area?.id;
            select.disabled = id !== area?.id || !gradeFilter.value;
        }
        const grade = gradeFilter.value;
        const competence = area?.competencias.find(item => item.id === selects.get(area.id).value);
        if (writeUrl) history.replaceState(null, '', selectionUrl(area?.id, grade, competence?.id));

        const areaActivities = area ? activities.filter(item => item.areaId === area.id) : activities;
        summary.textContent = area
            ? `${area.nombre} · ${areaActivities.length} actividades en el plan · ${countLabel(areaActivities)}`
            : `${catalog.areas.length} áreas · ${competenceCount} competencias · ${activities.length} actividades en el plan · ${countLabel(activities)}`;
        results.replaceChildren();
        if (!area) {
            status.textContent = 'Selecciona un área para comenzar.';
            results.append(renderGlobalCoverage(catalog, activities));
            return;
        }
        if (!grade) {
            status.textContent = 'Selecciona un grado.';
            return;
        }
        if (!competence) {
            status.textContent = `Selecciona una competencia de ${area.nombre} para ver sus actividades.`;
            results.append(competenceOverview(areaActivities, area, grade));
            return;
        }

        const filtered = areaActivities.filter(item => item.grade === grade && item.competenceId === competence.id);
        status.textContent = `${grade}.º de secundaria · ${competence.nombre} · ${filtered.length} actividades · ${countLabel(filtered)}`;
        if (!filtered.some(activity => activity.state === 'lista')) {
            status.textContent += '. Esta selección aún no tiene archivos descargables.';
        }
        const curriculum = element('div', '', 'ea-curriculo');
        curriculum.append(element('p', `Ciclo ${Number(grade) <= 2 ? 'VI' : 'VII'} · ${competence.grados[grade].desempeno}`));
        if (area.apoyo) curriculum.append(element('p', `Apoyo previsto · ${area.apoyo}`));
        results.append(curriculum, ...filtered.map(activity => renderActivity(activity, area, competence)));
    }

    areaFilter.addEventListener('change', () => {
        for (const select of selects.values()) select.value = '';
        update(true);
    });
    gradeFilter.addEventListener('change', () => update(true));

    const params = new URLSearchParams(location.search);
    const area = byArea.get(params.get('area'));
    if (area) {
        areaFilter.value = area.id;
        if (/^[1-5]$/.test(params.get('grado'))) {
            gradeFilter.value = params.get('grado');
            const competence = params.get('competencia');
            if (area.competencias.some(item => item.id === competence)) selects.get(area.id).value = competence;
        }
    }
    update(false);
    document.querySelector('#ea-filtros').hidden = false;
}

try {
    init(catalogoEA);
} catch (error) {
    console.error(error);
    status.textContent = 'No se pudo cargar el catálogo. Comprueba que catalogo.js esté en la carpeta de EA y vuelve a cargar la página.';
}
