export declare class Calendar {
    table: any;
    canvas: any;
    prevMonth: any;
    nextMonth: any;
    now: any;
    maxDays: any;
    selected: any;
    mapping: any;
    constructor(table: any, canvas: any, prevMonth: any, nextMonth: any);
    handler(ev: any): void;
    static fillTableRow(stream: any): string;
    renderTable(): void;
    select(day: any): void;
    fetchEvents(): Promise<any>;
    initCanvas(): Promise<void>;
    monthShift(mode: any): void;
    prev(): void;
    next(): void;
}
//# sourceMappingURL=calendar.d.mts.map